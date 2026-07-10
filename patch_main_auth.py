import re

with open('app/src/main/java/com/example/MainActivity.kt', 'r') as f:
    content = f.read()

content = content.replace("""        Screen.AUTH -> {
            com.example.ui.AuthScreen(
                onAuthSuccess = { currentScreen = Screen.USER_DASHBOARD }
            )
        }""",
"""        Screen.AUTH -> {
            com.example.ui.AuthScreen(
                onAuthSuccess = { 
                    viewModel.syncKeywords()
                    currentScreen = Screen.USER_DASHBOARD 
                }
            )
        }""")

content = content.replace("""                IconButton(onClick = {
                    com.google.firebase.auth.FirebaseAuth.getInstance().signOut()
                    // Re-trigger recomposition or navigate
                    val activity = context as? android.app.Activity
                    activity?.recreate()
                })""",
"""                IconButton(onClick = {
                    viewModel.logout()
                    // Restart to show auth screen
                    val activity = context as? android.app.Activity
                    activity?.recreate()
                })""")

with open('app/src/main/java/com/example/MainActivity.kt', 'w') as f:
    f.write(content)
