import re

with open('app/src/main/java/com/example/network/FirebaseSyncManager.kt', 'r') as f:
    content = f.read()

content = content.replace(
'''data class AdminConfig(
    val adminEmail: String = "mdsalmankhan445566@gmail.com",
    val adminPassword: String = "Salman0139@",
    val isAppLocked: Boolean = false
)''',
'''data class AdminConfig(
    val adminEmail: String = "mdsalmankhan445566@gmail.com",
    val adminPassword: String = "Salman0139@",
    val isAppLocked: Boolean = false,
    val emergencyLink: String = "https://wa.me/8801601856499"
)'''
)

content = content.replace(
'''                    val email = if (fields.has("adminEmail")) fields.getJSONObject("adminEmail").optString("stringValue", "mdsalmankhan445566@gmail.com") else "mdsalmankhan445566@gmail.com"
                    val password = if (fields.has("adminPassword")) fields.getJSONObject("adminPassword").optString("stringValue", "Salman0139@") else "Salman0139@"
                    val isLocked = if (fields.has("isAppLocked")) fields.getJSONObject("isAppLocked").optBoolean("booleanValue", false) else false
                    return AdminConfig(email, password, isLocked)''',
'''                    val email = if (fields.has("adminEmail")) fields.getJSONObject("adminEmail").optString("stringValue", "mdsalmankhan445566@gmail.com") else "mdsalmankhan445566@gmail.com"
                    val password = if (fields.has("adminPassword")) fields.getJSONObject("adminPassword").optString("stringValue", "Salman0139@") else "Salman0139@"
                    val isLocked = if (fields.has("isAppLocked")) fields.getJSONObject("isAppLocked").optBoolean("booleanValue", false) else false
                    val emergencyLink = if (fields.has("emergencyLink")) fields.getJSONObject("emergencyLink").optString("stringValue", "https://wa.me/8801601856499") else "https://wa.me/8801601856499"
                    return AdminConfig(email, password, isLocked, emergencyLink)'''
)

content = content.replace(
'''            val jsonBody = JSONObject().apply {
                put("fields", JSONObject().apply {
                    put("adminEmail", JSONObject().apply {
                        put("stringValue", config.adminEmail)
                    })
                    put("adminPassword", JSONObject().apply {
                        put("stringValue", config.adminPassword)
                    })
                    put("isAppLocked", JSONObject().apply {
                        put("booleanValue", config.isAppLocked)
                    })
                })
            }''',
'''            val jsonBody = JSONObject().apply {
                put("fields", JSONObject().apply {
                    put("adminEmail", JSONObject().apply {
                        put("stringValue", config.adminEmail)
                    })
                    put("adminPassword", JSONObject().apply {
                        put("stringValue", config.adminPassword)
                    })
                    put("isAppLocked", JSONObject().apply {
                        put("booleanValue", config.isAppLocked)
                    })
                    put("emergencyLink", JSONObject().apply {
                        put("stringValue", config.emergencyLink)
                    })
                })
            }'''
)

with open('app/src/main/java/com/example/network/FirebaseSyncManager.kt', 'w') as f:
    f.write(content)

