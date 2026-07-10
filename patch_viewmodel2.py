import re

with open('app/src/main/java/com/example/viewmodel/MainViewModel.kt', 'r') as f:
    content = f.read()

content = content.replace("""    init {
        syncKeywords()
    }

    fun syncKeywords() {
        viewModelScope.launch(Dispatchers.IO) {
            try {
                repository.deleteAll()
                val remoteWords = FirebaseSyncManager.fetchKeywords()
                if (remoteWords.isNotEmpty()) {
                    val keywordEntities = remoteWords.map { Keyword(it) }
                    repository.insertAll(keywordEntities)
                }
            } catch (e: Exception) {
                e.printStackTrace()
            }
        }
    }

    fun logout() {
        com.google.firebase.auth.FirebaseAuth.getInstance().signOut()
        viewModelScope.launch(Dispatchers.IO) {
            repository.deleteAll()
        }
    }
        
        syncAdminConfig()
    }""",
"""    init {
        syncKeywords()
        syncAdminConfig()
    }

    fun syncKeywords() {
        viewModelScope.launch(Dispatchers.IO) {
            try {
                repository.deleteAll()
                val remoteWords = FirebaseSyncManager.fetchKeywords()
                if (remoteWords.isNotEmpty()) {
                    val keywordEntities = remoteWords.map { Keyword(it) }
                    repository.insertAll(keywordEntities)
                }
            } catch (e: Exception) {
                e.printStackTrace()
            }
        }
    }

    fun logout() {
        com.google.firebase.auth.FirebaseAuth.getInstance().signOut()
        viewModelScope.launch(Dispatchers.IO) {
            repository.deleteAll()
        }
    }""")

with open('app/src/main/java/com/example/viewmodel/MainViewModel.kt', 'w') as f:
    f.write(content)
