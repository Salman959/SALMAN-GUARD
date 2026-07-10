import re

with open('app/src/main/java/com/example/network/FirebaseSyncManager.kt', 'r') as f:
    content = f.read()

new_methods = """    data class UserInfo(val uid: String, val email: String, val name: String)

    fun saveUser(uid: String, email: String, name: String) {
        var connection: HttpURLConnection? = null
        try {
            val url = URL("https://firestore.googleapis.com/v1/projects/$PROJECT_ID/databases/(default)/documents/users_info/$uid?key=$API_KEY")
            connection = url.openConnection() as HttpURLConnection
            connection.requestMethod = "PATCH"
            connection.connectTimeout = 8000
            connection.readTimeout = 8000
            connection.doOutput = true
            connection.setRequestProperty("Content-Type", "application/json")
            connection.setRequestProperty("Accept", "application/json")
            val jsonBody = JSONObject().apply {
                put("fields", JSONObject().apply {
                    put("email", JSONObject().apply { put("stringValue", email) })
                    put("name", JSONObject().apply { put("stringValue", name) })
                    put("uid", JSONObject().apply { put("stringValue", uid) })
                })
            }
            val writer = OutputStreamWriter(connection.outputStream)
            writer.write(jsonBody.toString())
            writer.flush()
            writer.close()
            connection.responseCode
        } catch (e: Exception) {
            Log.e(TAG, "Error saving user to Firebase: ${e.message}", e)
        } finally {
            connection?.disconnect()
        }
    }

    fun fetchAllUsers(): List<UserInfo> {
        val usersList = mutableListOf<UserInfo>()
        var connection: HttpURLConnection? = null
        try {
            val url = URL("https://firestore.googleapis.com/v1/projects/$PROJECT_ID/databases/(default)/documents/users_info?key=$API_KEY")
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
                if (jsonResponse.has("documents")) {
                    val documents = jsonResponse.getJSONArray("documents")
                    for (i in 0 until documents.length()) {
                        val doc = documents.getJSONObject(i)
                        if (doc.has("fields")) {
                            val fields = doc.getJSONObject("fields")
                            val email = if (fields.has("email")) fields.getJSONObject("email").optString("stringValue", "") else ""
                            val name = if (fields.has("name")) fields.getJSONObject("name").optString("stringValue", "") else ""
                            val uid = if (fields.has("uid")) fields.getJSONObject("uid").optString("stringValue", "") else ""
                            usersList.add(UserInfo(uid, email, name))
                        }
                    }
                }
            } else {
                Log.e(TAG, "Fetch users failed with response code: $responseCode")
            }
        } catch (e: Exception) {
            Log.e(TAG, "Error fetching users from Firebase: ${e.message}", e)
        } finally {
            connection?.disconnect()
        }
        return usersList
    }
"""

content = content.replace("    // Fetch all keywords from Firestore", new_methods + "\n    // Fetch all keywords from Firestore")

with open('app/src/main/java/com/example/network/FirebaseSyncManager.kt', 'w') as f:
    f.write(content)
