import re

with open('app/src/main/java/com/example/viewmodel/MainViewModel.kt', 'r') as f:
    content = f.read()

# Remove saveAdminConfig from lockApp
content = content.replace("""        viewModelScope.launch(Dispatchers.IO) {
            FirebaseSyncManager.saveAdminConfig(
                com.example.network.AdminConfig(adminEmail, adminPassword, true)
            )
        }""", "")

# Prevent syncAdminConfig from locking the app locally based on global config
content = content.replace("""                // If remote says locked, and the current session is not unlocked, lock the UI
                if (config.isAppLocked && !prefs.getBoolean("session_unlocked", false)) {
                    isCurrentlyLocked = true
                } else if (!config.isAppLocked) {
                    isCurrentlyLocked = false
                }""",
"""                // App lock is now purely local per user, so we ignore config.isAppLocked here.""")

with open('app/src/main/java/com/example/viewmodel/MainViewModel.kt', 'w') as f:
    f.write(content)
