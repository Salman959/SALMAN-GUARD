import re

with open('app/src/main/java/com/example/network/FirebaseSyncManager.kt', 'r') as f:
    content = f.read()

# Change return type to List<String>? and return null on failure
new_fetch = """    fun fetchKeywords(): List<String>? {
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
    }"""

# Need to replace the old fetchKeywords function. Let's use regex.
content = re.sub(
    r"    fun fetchKeywords\(\): List<String> \{.*?return keywordsList\n    \}",
    new_fetch,
    content,
    flags=re.DOTALL
)

with open('app/src/main/java/com/example/network/FirebaseSyncManager.kt', 'w') as f:
    f.write(content)
