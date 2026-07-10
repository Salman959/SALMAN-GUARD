import re

with open('app/src/main/java/com/example/MainActivity.kt', 'r') as f:
    content = f.read()

content = content.replace("var currentScreen by remember { mutableStateOf(Screen.USER_DASHBOARD) }",
"""var currentScreen by remember { 
        mutableStateOf(if (com.google.firebase.auth.FirebaseAuth.getInstance().currentUser != null) Screen.USER_DASHBOARD else Screen.AUTH) 
    }""")

content = content.replace("""    when (currentScreen) {""",
"""    when (currentScreen) {
        Screen.AUTH -> {
            com.example.ui.AuthScreen(
                onAuthSuccess = { currentScreen = Screen.USER_DASHBOARD }
            )
        }""")

content = content.replace("""import com.example.ui.theme.MyApplicationTheme""",
"""import com.example.ui.theme.MyApplicationTheme
import com.example.ui.AuthScreen""")

with open('app/src/main/java/com/example/MainActivity.kt', 'w') as f:
    f.write(content)
