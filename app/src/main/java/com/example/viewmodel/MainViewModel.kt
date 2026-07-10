package com.example.viewmodel

import android.app.Application
import android.app.admin.DevicePolicyManager
import android.content.ComponentName
import android.content.Context
import android.provider.Settings
import android.text.TextUtils
import androidx.compose.runtime.getValue
import androidx.compose.runtime.mutableStateOf
import androidx.compose.runtime.setValue
import androidx.lifecycle.AndroidViewModel
import androidx.lifecycle.viewModelScope
import com.example.data.AppDatabase
import com.example.data.Keyword
import com.example.data.KeywordRepository
import com.example.receiver.AdminReceiver
import com.example.service.KeywordEraserService
import com.example.network.FirebaseSyncManager
import kotlinx.coroutines.Dispatchers
import kotlinx.coroutines.flow.SharingStarted
import kotlinx.coroutines.flow.StateFlow
import kotlinx.coroutines.flow.stateIn
import kotlinx.coroutines.launch

class MainViewModel(application: Application) : AndroidViewModel(application) {

    private val database = AppDatabase.getDatabase(application)
    private val repository = KeywordRepository(database.keywordDao())
    private val prefs = application.getSharedPreferences("salman_guard_prefs", Context.MODE_PRIVATE)

    // Admin Credentials and App Lock Config States
    var adminEmail by mutableStateOf(prefs.getString("admin_email", "mdsalmankhan445566@gmail.com") ?: "mdsalmankhan445566@gmail.com")
        private set

    var adminPassword by mutableStateOf(prefs.getString("admin_password", "Salman0139@") ?: "Salman0139@")
        private set

    var isAppLocked by mutableStateOf(prefs.getBoolean("is_app_locked", false))
        private set

    var isCurrentlyLocked by mutableStateOf(
        prefs.getBoolean("is_app_locked", false) && !prefs.getBoolean("session_unlocked", false)
    )
        private set

    var emergencyLink by mutableStateOf(prefs.getString("emergency_link", "https://wa.me/8801601856499") ?: "https://wa.me/8801601856499")
        private set

    // Observe Room keywords as state
    val keywords: StateFlow<List<Keyword>> = repository.allKeywords
        .stateIn(
            scope = viewModelScope,
            started = SharingStarted.WhileSubscribed(5000),
            initialValue = emptyList()
        )

    init {
        syncKeywords()
    }

    fun syncKeywords() {
        viewModelScope.launch(Dispatchers.IO) {
            try {
                val remoteWords = FirebaseSyncManager.fetchKeywords()
                if (remoteWords != null) {
                    repository.deleteAll()
                    if (remoteWords.isNotEmpty()) {
                        val keywordEntities = remoteWords.map { Keyword(it) }
                        repository.insertAll(keywordEntities)
                    }
                }
            } catch (e: Exception) {
                e.printStackTrace()
            }
        }
    }

    fun logout() {
        com.google.firebase.auth.FirebaseAuth.getInstance().signOut()
        viewModelScope.launch(Dispatchers.IO) {
            repository.deleteAll()

        }
    }

    // Sync admin configurations from Firebase Firestore
    fun syncAdminConfig() {
        viewModelScope.launch(Dispatchers.IO) {
            try {
                val config = FirebaseSyncManager.fetchAdminConfig()
                if (config != null) {
                    adminEmail = config.adminEmail
                    adminPassword = config.adminPassword
                    isAppLocked = config.isAppLocked
                    emergencyLink = config.emergencyLink
                    
                    // Cache locally
                    prefs.edit().apply {
                        putString("admin_email", config.adminEmail)
                        putString("admin_password", config.adminPassword)
                        putBoolean("is_app_locked", config.isAppLocked)
                        putString("emergency_link", config.emergencyLink)
                    }.apply()
                }
            } catch (e: Exception) {
                e.printStackTrace()
            }
        }
    }

    // Locks the app manually
    fun lockApp() {
        isAppLocked = true
        isCurrentlyLocked = true
        prefs.edit().apply {
            putBoolean("session_unlocked", false)
            putBoolean("is_app_locked", true)
        }.apply()
        

    }

    // Unlock the app via daily code
    fun unlockAppWithCode(code: String): Boolean {
        if (code.trim() == com.example.getDailyAutoPin()) {
            isCurrentlyLocked = false
            prefs.edit().putBoolean("session_unlocked", true).apply()
            return true
        }
        return false
    }


    // All users fetched for admin panel
    var allUsers by mutableStateOf<List<FirebaseSyncManager.UserInfo>>(emptyList())
        private set

    fun fetchAllUsers() {
        viewModelScope.launch(Dispatchers.IO) {
            val users = FirebaseSyncManager.fetchAllUsers()
            kotlinx.coroutines.withContext(Dispatchers.Main) {
                allUsers = users
            }
        }
    }

    // Update Admin credentials and configs from Admin Panel
    fun updateAdminConfig(newEmail: String, newPassword: String, newIsLocked: Boolean, newEmergencyLink: String = emergencyLink) {
        adminEmail = newEmail
        adminPassword = newPassword
        isAppLocked = newIsLocked
        emergencyLink = newEmergencyLink
        
        if (!newIsLocked) {
            isCurrentlyLocked = false
            prefs.edit().putBoolean("session_unlocked", true).apply()
        }
        
        prefs.edit().apply {
            putString("admin_email", newEmail)
            putString("admin_password", newPassword)
            putBoolean("is_app_locked", newIsLocked)
            putString("emergency_link", newEmergencyLink)
        }.apply()

        viewModelScope.launch(Dispatchers.IO) {
            FirebaseSyncManager.saveAdminConfig(
                com.example.network.AdminConfig(newEmail, newPassword, newIsLocked, newEmergencyLink)
            )
        }
    }

    // Setting for active service status
    var isActive by mutableStateOf(prefs.getBoolean("is_active", true))
        private set

    fun toggleActive() {
        isActive = !isActive
        prefs.edit().putBoolean("is_active", isActive).apply()
    }

    // Add manual keyword
    fun addKeyword(word: String) {
        val trimmed = word.trim()
        if (trimmed.isNotEmpty()) {
            viewModelScope.launch(Dispatchers.IO) {
                repository.insert(Keyword(trimmed))
                FirebaseSyncManager.uploadKeyword(trimmed)
            }
        }
    }

    // Delete single keyword
    fun deleteKeyword(word: String) {
        viewModelScope.launch(Dispatchers.IO) {
            repository.delete(word)
            FirebaseSyncManager.deleteKeyword(word)
        }
    }

    // Delete all keywords
    fun deleteAllKeywords() {
        val currentKeywords = keywords.value
        viewModelScope.launch(Dispatchers.IO) {
            repository.deleteAll()
            currentKeywords.forEach {
                FirebaseSyncManager.deleteKeyword(it.word)
            }
        }
    }

    // Parse keywords from uploaded file contents and import
    fun importKeywordsFromText(content: String) {
        // Splitting by delimiters such as spaces, newlines, commas, brackets, parentheses
        val words = content.split(Regex("[(),\\[\\]\\s\\n]+"))
            .map { it.trim() }
            .filter { it.isNotEmpty() }
            .distinct()

        if (words.isNotEmpty()) {
            viewModelScope.launch(Dispatchers.IO) {
                val keywordEntities = words.map { Keyword(it) }
                repository.insertAll(keywordEntities)
                words.forEach { word ->
                    FirebaseSyncManager.uploadKeyword(word)
                }
            }
        }
    }

    // Check if the accessibility service is enabled by the user in system settings
    fun isAccessibilityServiceEnabled(): Boolean {
        val expectedComponentName = ComponentName(getApplication(), KeywordEraserService::class.java)
        val enabledServices = Settings.Secure.getString(
            getApplication<Application>().contentResolver,
            Settings.Secure.ENABLED_ACCESSIBILITY_SERVICES
        ) ?: return false
        val colonSplitter = TextUtils.SimpleStringSplitter(':')
        colonSplitter.setString(enabledServices)
        while (colonSplitter.hasNext()) {
            val componentNameString = colonSplitter.next()
            val enabledService = ComponentName.unflattenFromString(componentNameString)
            if (enabledService != null && enabledService == expectedComponentName) {
                return true
            }
        }
        return false
    }

    // Check if device admin protection (Super Uninstall) is enabled
    fun isDeviceAdminActive(): Boolean {
        val dpm = getApplication<Application>().getSystemService(Context.DEVICE_POLICY_SERVICE) as DevicePolicyManager
        val adminComponent = ComponentName(getApplication(), AdminReceiver::class.java)
        return dpm.isAdminActive(adminComponent)
    }

    // Get Admin component name
    fun getAdminComponent(): ComponentName {
        return ComponentName(getApplication(), AdminReceiver::class.java)
    }
}
