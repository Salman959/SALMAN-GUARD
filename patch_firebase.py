import re

with open('app/src/main/java/com/example/network/FirebaseSyncManager.kt', 'r') as f:
    content = f.read()

content = content.replace("""    // Fetch all keywords from Firestore
    fun fetchKeywords(): List<String> {""",
"""    private fun getUserId(): String {
        return com.google.firebase.auth.FirebaseAuth.getInstance().currentUser?.uid ?: "anonymous"
    }

    // Fetch all keywords from Firestore
    fun fetchKeywords(): List<String> {""")

content = content.replace("""val url = URL("$BASE_URL?key=$API_KEY")""", """val url = URL("https://firestore.googleapis.com/v1/projects/$PROJECT_ID/databases/(default)/documents/users/${getUserId()}/keywords?key=$API_KEY")""")
content = content.replace("""val url = URL("$BASE_URL/$encodedWord?key=$API_KEY")""", """val url = URL("https://firestore.googleapis.com/v1/projects/$PROJECT_ID/databases/(default)/documents/users/${getUserId()}/keywords/$encodedWord?key=$API_KEY")""")

with open('app/src/main/java/com/example/network/FirebaseSyncManager.kt', 'w') as f:
    f.write(content)
