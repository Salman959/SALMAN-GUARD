import re

with open('app/src/main/java/com/example/viewmodel/MainViewModel.kt', 'r') as f:
    content = f.read()

content = content.replace(
'''    var isCurrentlyLocked by mutableStateOf(
        prefs.getBoolean("is_app_locked", false) && !prefs.getBoolean("session_unlocked", false)
    )
        private set''',
'''    var isCurrentlyLocked by mutableStateOf(
        prefs.getBoolean("is_app_locked", false) && !prefs.getBoolean("session_unlocked", false)
    )
        private set

    var emergencyLink by mutableStateOf(prefs.getString("emergency_link", "https://wa.me/8801601856499") ?: "https://wa.me/8801601856499")
        private set'''
)

content = content.replace(
'''                    adminEmail = config.adminEmail
                    adminPassword = config.adminPassword
                    isAppLocked = config.isAppLocked
                    
                    // Cache locally
                    prefs.edit().apply {
                        putString("admin_email", config.adminEmail)
                        putString("admin_password", config.adminPassword)
                        putBoolean("is_app_locked", config.isAppLocked)
                    }.apply()''',
'''                    adminEmail = config.adminEmail
                    adminPassword = config.adminPassword
                    isAppLocked = config.isAppLocked
                    emergencyLink = config.emergencyLink
                    
                    // Cache locally
                    prefs.edit().apply {
                        putString("admin_email", config.adminEmail)
                        putString("admin_password", config.adminPassword)
                        putBoolean("is_app_locked", config.isAppLocked)
                        putString("emergency_link", config.emergencyLink)
                    }.apply()'''
)

content = content.replace(
'''    fun updateAdminConfig(newEmail: String, newPassword: String, newIsLocked: Boolean) {
        adminEmail = newEmail
        adminPassword = newPassword
        isAppLocked = newIsLocked
        prefs.edit().apply {
            putString("admin_email", newEmail)
            putString("admin_password", newPassword)
            putBoolean("is_app_locked", newIsLocked)
        }.apply()
        
        viewModelScope.launch(Dispatchers.IO) {
            FirebaseSyncManager.saveAdminConfig(AdminConfig(newEmail, newPassword, newIsLocked))
        }
    }''',
'''    fun updateAdminConfig(newEmail: String, newPassword: String, newIsLocked: Boolean, newEmergencyLink: String = emergencyLink) {
        adminEmail = newEmail
        adminPassword = newPassword
        isAppLocked = newIsLocked
        emergencyLink = newEmergencyLink
        prefs.edit().apply {
            putString("admin_email", newEmail)
            putString("admin_password", newPassword)
            putBoolean("is_app_locked", newIsLocked)
            putString("emergency_link", newEmergencyLink)
        }.apply()
        
        viewModelScope.launch(Dispatchers.IO) {
            FirebaseSyncManager.saveAdminConfig(AdminConfig(newEmail, newPassword, newIsLocked, newEmergencyLink))
        }
    }'''
)

with open('app/src/main/java/com/example/viewmodel/MainViewModel.kt', 'w') as f:
    f.write(content)

