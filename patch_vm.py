import re

with open('app/src/main/java/com/example/viewmodel/MainViewModel.kt', 'r') as f:
    content = f.read()

new_sync = """    fun syncKeywords() {
        viewModelScope.launch(Dispatchers.IO) {
            try {
                val remoteWords = FirebaseSyncManager.fetchKeywords()
                if (remoteWords != null) {
                    repository.deleteAll()
                    if (remoteWords.isNotEmpty()) {
                        val keywordEntities = remoteWords.map { Keyword(it) }
                        repository.insertAll(keywordEntities)
                    }
                }
            } catch (e: Exception) {
                e.printStackTrace()
            }
        }
    }"""

content = re.sub(
    r"    fun syncKeywords\(\) \{.*?\}\n    \}",
    new_sync,
    content,
    flags=re.DOTALL
)

with open('app/src/main/java/com/example/viewmodel/MainViewModel.kt', 'w') as f:
    f.write(content)
