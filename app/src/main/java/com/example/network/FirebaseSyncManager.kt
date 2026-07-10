package com.example.network

import android.util.Log
import org.json.JSONObject
import java.io.BufferedReader
import java.io.InputStreamReader
import java.io.OutputStreamWriter
import java.net.HttpURLConnection
import java.net.URL
import java.net.URLDecoder
import java.net.URLEncoder

data class AdminConfig(
    val adminEmail: String = "mdsalmankhan445566@gmail.com",
    val adminPassword: String = "Salman0139@",
    val isAppLocked: Boolean = false,
    val emergencyLink: String = "https://wa.me/8801601856499"
)

object FirebaseSyncManager {
    private const val TAG = "FirebaseSyncManager"
    private const val PROJECT_ID = "salman-guard"
    private const val API_KEY = "AIzaSyAt8gLmBaVPS_MPF7paco7sU2f8UXEm4Uo"
    private const val BASE_URL = "https://firestore.googleapis.com/v1/projects/$PROJECT_ID/databases/(default)/documents/keywords"
    private const val CONFIG_URL = "https://firestore.googleapis.com/v1/projects/$PROJECT_ID/databases/(default)/documents/config/admin_settings"

    // Fetch Admin Configuration
    fun fetchAdminConfig(): AdminConfig? {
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
                    val emergencyLink = if (fields.has("emergencyLink")) fields.getJSONObject("emergencyLink").optString("stringValue", "https://wa.me/8801601856499") else "https://wa.me/8801601856499"
                    return AdminConfig(email, password, isLocked, emergencyLink)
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
    }

    // Save Admin Configuration
    fun saveAdminConfig(config: AdminConfig) {
        var connection: HttpURLConnection? = null
        try {
            val url = URL("$CONFIG_URL?key=$API_KEY")
            connection = url.openConnection() as HttpURLConnection
            connection.requestMethod = "PATCH"
            connection.connectTimeout = 8000
            connection.readTimeout = 8000
            connection.doOutput = true
            connection.setRequestProperty("Content-Type", "application/json")
            connection.setRequestProperty("Accept", "application/json")

            val jsonBody = JSONObject().apply {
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
            }

            val writer = OutputStreamWriter(connection.outputStream)
            writer.write(jsonBody.toString())
            writer.flush()
            writer.close()

            val responseCode = connection.responseCode
            if (responseCode != HttpURLConnection.HTTP_OK && responseCode != 201) {
                Log.e(TAG, "Save admin config failed: $responseCode")
            }
        } catch (e: Exception) {
            Log.e(TAG, "Error saving admin config to Firebase: ${e.message}", e)
        } finally {
            connection?.disconnect()
        }
    }

    private fun getUserId(): String {
        return com.google.firebase.auth.FirebaseAuth.getInstance().currentUser?.uid ?: "anonymous"
    }

    data class UserInfo(val uid: String, val email: String, val name: String)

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

    // Fetch all keywords from Firestore
    fun fetchKeywords(): List<String>? {
        val keywordsList = mutableListOf<String>()
        var connection: HttpURLConnection? = null
        try {
            val url = URL("https://firestore.googleapis.com/v1/projects/$PROJECT_ID/databases/(default)/documents/users/${getUserId()}/keywords?key=$API_KEY")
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
                        val namePath = doc.getString("name")
                        val wordId = namePath.substringAfterLast("/")
                        val word = URLDecoder.decode(wordId, "UTF-8")
                        if (word.isNotEmpty()) {
                            keywordsList.add(word)
                        }
                    }
                }
                return keywordsList
            } else {
                Log.e(TAG, "Fetch keywords failed with response code: $responseCode")
                return null
            }
        } catch (e: Exception) {
            Log.e(TAG, "Error fetching keywords from Firebase: ${e.message}", e)
            return null
        } finally {
            connection?.disconnect()
        }
    }

    // Add a single keyword to Firestore
    fun uploadKeyword(word: String) {
        if (word.isEmpty()) return
        var connection: HttpURLConnection? = null
        try {
            val encodedWord = URLEncoder.encode(word, "UTF-8")
            val url = URL("https://firestore.googleapis.com/v1/projects/$PROJECT_ID/databases/(default)/documents/users/${getUserId()}/keywords/$encodedWord?key=$API_KEY")
            
            connection = url.openConnection() as HttpURLConnection
            connection.requestMethod = "PATCH"
            connection.connectTimeout = 8000
            connection.readTimeout = 8000
            connection.doOutput = true
            connection.setRequestProperty("Content-Type", "application/json")
            connection.setRequestProperty("Accept", "application/json")

            val jsonBody = JSONObject().apply {
                put("fields", JSONObject().apply {
                    put("word", JSONObject().apply {
                        put("stringValue", word)
                    })
                })
            }

            val writer = OutputStreamWriter(connection.outputStream)
            writer.write(jsonBody.toString())
            writer.flush()
            writer.close()

            val responseCode = connection.responseCode
            if (responseCode != HttpURLConnection.HTTP_OK && responseCode != 201) {
                Log.e(TAG, "Upload keyword '$word' failed: $responseCode")
            }
        } catch (e: Exception) {
            Log.e(TAG, "Error uploading keyword to Firebase: ${e.message}", e)
        } finally {
            connection?.disconnect()
        }
    }

    // Delete a single keyword from Firestore
    fun deleteKeyword(word: String) {
        if (word.isEmpty()) return
        var connection: HttpURLConnection? = null
        try {
            val encodedWord = URLEncoder.encode(word, "UTF-8")
            val url = URL("https://firestore.googleapis.com/v1/projects/$PROJECT_ID/databases/(default)/documents/users/${getUserId()}/keywords/$encodedWord?key=$API_KEY")
            connection = url.openConnection() as HttpURLConnection
            connection.requestMethod = "DELETE"
            connection.connectTimeout = 8000
            connection.readTimeout = 8000

            val responseCode = connection.responseCode
            if (responseCode != HttpURLConnection.HTTP_OK && responseCode != 204) {
                Log.e(TAG, "Delete keyword '$word' failed: $responseCode")
            }
        } catch (e: Exception) {
            Log.e(TAG, "Error deleting keyword from Firebase: ${e.message}", e)
        } finally {
            connection?.disconnect()
        }
    }
}
