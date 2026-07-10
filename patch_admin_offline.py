import re

with open('app/src/main/java/com/example/network/FirebaseSyncManager.kt', 'r') as f:
    content = f.read()

new_fetch = """    fun fetchAdminConfig(): AdminConfig? {
        var connection: HttpURLConnection? = null
        try {
            val url = URL("$CONFIG_URL?key=$API_KEY")
            connection = url.openConnection() as HttpURLConnection
            connection.requestMethod = "GET"
            connection.connectTimeout = 8000
            connection.readTimeout = 8000
            connection.setRequestProperty("Accept", "application/json")
            val responseCode = connection.responseCode
            if (responseCode == HttpURLConnection.HTTP_OK) {
                val reader = BufferedReader(InputStreamReader(connection.inputStream))
                val response = StringBuilder()
                var line: String?
                while (reader.readLine().also { line = it } != null) {
                    response.append(line)
                }
                reader.close()
                val jsonResponse = JSONObject(response.toString())
                if (jsonResponse.has("fields")) {
                    val fields = jsonResponse.getJSONObject("fields")
                    val email = if (fields.has("adminEmail")) fields.getJSONObject("adminEmail").optString("stringValue", "mdsalmankhan445566@gmail.com") else "mdsalmankhan445566@gmail.com"
                    val password = if (fields.has("adminPassword")) fields.getJSONObject("adminPassword").optString("stringValue", "Salman0139@") else "Salman0139@"
                    val isLocked = if (fields.has("isAppLocked")) fields.getJSONObject("isAppLocked").optBoolean("booleanValue", false) else false
                    return AdminConfig(email, password, isLocked)
                }
                return AdminConfig() // Default if empty
            } else {
                Log.e(TAG, "Fetch admin config failed with response code: $responseCode")
                return null
            }
        } catch (e: Exception) {
            Log.e(TAG, "Error fetching admin config from Firebase: ${e.message}", e)
            return null
        } finally {
            connection?.disconnect()
        }
    }"""

content = re.sub(
    r"    fun fetchAdminConfig\(\): AdminConfig \{.*?return AdminConfig\(\) // Default values\n    \}",
    new_fetch,
    content,
    flags=re.DOTALL
)

with open('app/src/main/java/com/example/network/FirebaseSyncManager.kt', 'w') as f:
    f.write(content)

with open('app/src/main/java/com/example/viewmodel/MainViewModel.kt', 'r') as f:
    content2 = f.read()

new_sync = """    fun syncAdminConfig() {
        viewModelScope.launch(Dispatchers.IO) {
            try {
                val config = FirebaseSyncManager.fetchAdminConfig()
                if (config != null) {
                    adminEmail = config.adminEmail
                    adminPassword = config.adminPassword
                    isAppLocked = config.isAppLocked
                    
                    // Cache locally
                    prefs.edit().apply {
                        putString("admin_email", config.adminEmail)
                        putString("admin_password", config.adminPassword)
                        putBoolean("is_app_locked", config.isAppLocked)
                    }.apply()
                }
            } catch (e: Exception) {
                e.printStackTrace()
            }
        }
    }"""

content2 = re.sub(
    r"    fun syncAdminConfig\(\) \{.*?\}\n    \}",
    new_sync,
    content2,
    flags=re.DOTALL
)

with open('app/src/main/java/com/example/viewmodel/MainViewModel.kt', 'w') as f:
    f.write(content2)

