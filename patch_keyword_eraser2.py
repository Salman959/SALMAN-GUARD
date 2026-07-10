import re

with open('app/src/main/java/com/example/service/KeywordEraserService.kt', 'r') as f:
    content = f.read()

content = content.replace("""        if (node == null || (!node.isEditable && node.className != "android.widget.EditText")) {
            var focusedNode = rootInActiveWindow?.findFocus(AccessibilityNodeInfo.FOCUS_INPUT)
            if (focusedNode == null && event.source?.className == "android.widget.EditText") {
                focusedNode = event.source
            }
            if (focusedNode != null) {
                node = focusedNode
            }
        }""",
"""        // Sometimes the source node might not say it is editable but it supports text replacement.
        // We will fall back to finding FOCUS_INPUT if the source node doesn't seem to be the one.
        val hasSetTextAction = node?.actionList?.contains(AccessibilityNodeInfo.AccessibilityAction.ACTION_SET_TEXT) == true
        if (node == null || (!node.isEditable && !hasSetTextAction)) {
            val focusedNode = rootInActiveWindow?.findFocus(AccessibilityNodeInfo.FOCUS_INPUT)
            if (focusedNode != null) {
                node = focusedNode
            }
        }""")

with open('app/src/main/java/com/example/service/KeywordEraserService.kt', 'w') as f:
    f.write(content)
