import re

with open('app/src/main/java/com/example/service/KeywordEraserService.kt', 'r') as f:
    content = f.read()

content = content.replace("""        if (node == null || !node.isEditable) {
            val focusedNode = rootInActiveWindow?.findFocus(AccessibilityNodeInfo.FOCUS_INPUT)
            if (focusedNode != null) {
                node = focusedNode
            }
        }

        if (node == null) return""",
"""        if (node == null || (!node.isEditable && node.className != "android.widget.EditText")) {
            var focusedNode = rootInActiveWindow?.findFocus(AccessibilityNodeInfo.FOCUS_INPUT)
            if (focusedNode == null && event.source?.className == "android.widget.EditText") {
                focusedNode = event.source
            }
            if (focusedNode != null) {
                node = focusedNode
            }
        }

        if (node == null) return""")

with open('app/src/main/java/com/example/service/KeywordEraserService.kt', 'w') as f:
    f.write(content)
