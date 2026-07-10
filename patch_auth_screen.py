import re

with open('app/src/main/java/com/example/ui/AuthScreen.kt', 'r') as f:
    content = f.read()

replacement = """                            AuthTab.SIGNUP -> {
                                auth.createUserWithEmailAndPassword(email.trim(), password)
                                    .addOnCompleteListener { task ->
                                        if (task.isSuccessful) {
                                            val uid = task.result?.user?.uid
                                            if (uid != null) {
                                                kotlinx.coroutines.CoroutineScope(kotlinx.coroutines.Dispatchers.IO).launch {
                                                    com.example.network.FirebaseSyncManager.saveUser(uid, email.trim(), name.trim())
                                                    kotlinx.coroutines.withContext(kotlinx.coroutines.Dispatchers.Main) {
                                                        isLoading = false
                                                        onAuthSuccess()
                                                    }
                                                }
                                            } else {
                                                isLoading = false
                                                onAuthSuccess()
                                            }
                                        } else {
                                            isLoading = false
                                            Toast.makeText(context, "Signup failed: ${task.exception?.message}", Toast.LENGTH_LONG).show()
                                        }
                                    }
                            }"""

content = re.sub(
    r"                            AuthTab\.SIGNUP -> \{\s*auth\.createUserWithEmailAndPassword.*?Toast\.makeText\(context, \"Signup failed: \$\{task\.exception\?\.message\}\", Toast\.LENGTH_LONG\)\.show\(\)\s*\}\s*\}\s*\}",
    replacement,
    content,
    flags=re.DOTALL
)

with open('app/src/main/java/com/example/ui/AuthScreen.kt', 'w') as f:
    f.write(content)
