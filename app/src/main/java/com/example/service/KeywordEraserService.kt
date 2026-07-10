package com.example.service

import android.accessibilityservice.AccessibilityService
import android.content.Context
import android.os.Bundle
import android.view.accessibility.AccessibilityEvent
import android.view.accessibility.AccessibilityNodeInfo
import com.example.data.AppDatabase
import com.example.data.KeywordRepository
import kotlinx.coroutines.CoroutineScope
import kotlinx.coroutines.Dispatchers
import kotlinx.coroutines.SupervisorJob
import kotlinx.coroutines.cancel
import kotlinx.coroutines.flow.collect
import kotlinx.coroutines.launch

class KeywordEraserService : AccessibilityService() {

    private val serviceScope = CoroutineScope(Dispatchers.Main + SupervisorJob())
    private var activeKeywords: List<String> = emptyList()

    override fun onServiceConnected() {
        super.onServiceConnected()
        val database = AppDatabase.getDatabase(this)
        val repository = KeywordRepository(database.keywordDao())
        
        // Dynamically observe database changes so we always have the freshest keyword list in memory
        serviceScope.launch {
            repository.allKeywords.collect { keywords ->
                activeKeywords = keywords.map { it.word }
            }
        }
    }

    override fun onAccessibilityEvent(event: AccessibilityEvent?) {
        if (event == null) return

        if (event.eventType != AccessibilityEvent.TYPE_VIEW_TEXT_CHANGED && 
            event.eventType != AccessibilityEvent.TYPE_WINDOW_CONTENT_CHANGED) return

        val prefs = getSharedPreferences("salman_guard_prefs", Context.MODE_PRIVATE)
        val isActive = prefs.getBoolean("is_active", true)
        if (!isActive) return

        var node = event.source

        // Sometimes the source node might not say it is editable but it supports text replacement.
        // We will fall back to finding FOCUS_INPUT if the source node doesn't seem to be the one.
        val hasSetTextAction = node?.actionList?.contains(AccessibilityNodeInfo.AccessibilityAction.ACTION_SET_TEXT) == true
        if (node == null || (!node.isEditable && !hasSetTextAction)) {
            val focusedNode = rootInActiveWindow?.findFocus(AccessibilityNodeInfo.FOCUS_INPUT)
            if (focusedNode != null) {
                node = focusedNode
            }
        }

        if (node == null) return
        
        try {
            val currentText = node.text?.toString() ?: ""
            if (currentText.isEmpty()) return

            val sortedKeywords = activeKeywords.sortedByDescending { it.length }
            val matchedKeyword = sortedKeywords.find { currentText.endsWith(it, ignoreCase = true) }

            if (matchedKeyword != null) {
                val startIndex = currentText.length - matchedKeyword.length
                val newText = currentText.substring(0, startIndex)

                val arguments = Bundle().apply {
                    putCharSequence(AccessibilityNodeInfo.ACTION_ARGUMENT_SET_TEXT_CHARSEQUENCE, newText)
                }
                val success = node.performAction(AccessibilityNodeInfo.ACTION_SET_TEXT, arguments)
                if (success) {
                    val selectionArgs = Bundle().apply {
                        putInt(AccessibilityNodeInfo.ACTION_ARGUMENT_SELECTION_START_INT, newText.length)
                        putInt(AccessibilityNodeInfo.ACTION_ARGUMENT_SELECTION_END_INT, newText.length)
                    }
                    node.performAction(AccessibilityNodeInfo.ACTION_SET_SELECTION, selectionArgs)
                }
            }
        } catch (e: Exception) {
            e.printStackTrace()
        } finally {
            // It's good practice to recycle the node if it was obtained from findFocus, 
            // but for simplicity and avoiding recycling event.source we might just leave it 
            // or carefully recycle.
        }
    }

    override fun onInterrupt() {
        // Required method for AccessibilityService
    }

    override fun onDestroy() {
        super.onDestroy()
        serviceScope.cancel()
    }
}
