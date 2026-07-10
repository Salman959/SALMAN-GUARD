import re

with open('app/src/main/java/com/example/viewmodel/MainViewModel.kt', 'r') as f:
    content = f.read()

old_func = """    fun updateAdminConfig(newEmail: String, newPassword: String, newIsLocked: Boolean) {
        adminEmail = newEmail
        adminPassword = newPassword
        isAppLocked = newIsLocked
        
        if (!newIsLocked) {
            isCurrentlyLocked = false
            prefs.edit().putBoolean("session_unlocked", true).apply()
        }
        
        prefs.edit().apply {
            putString("admin_email", newEmail)
            putString("admin_password", newPassword)
            putBoolean("is_app_locked", newIsLocked)
        }.apply()

        viewModelScope.launch(Dispatchers.IO) {
            FirebaseSyncManager.saveAdminConfig(
                com.example.network.AdminConfig(newEmail, newPassword, newIsLocked)
            )
        }
    }"""

new_func = """    fun updateAdminConfig(newEmail: String, newPassword: String, newIsLocked: Boolean, newEmergencyLink: String = emergencyLink) {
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
    }"""

content = content.replace(old_func, new_func)

with open('app/src/main/java/com/example/viewmodel/MainViewModel.kt', 'w') as f:
    f.write(content)
