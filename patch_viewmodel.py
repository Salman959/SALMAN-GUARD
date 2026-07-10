import re

with open('app/src/main/java/com/example/viewmodel/MainViewModel.kt', 'r') as f:
    content = f.read()

new_methods = """
    // All users fetched for admin panel
    var allUsers by mutableStateOf<List<FirebaseSyncManager.UserInfo>>(emptyList())
        private set

    fun fetchAllUsers() {
        viewModelScope.launch(Dispatchers.IO) {
            val users = FirebaseSyncManager.fetchAllUsers()
            kotlinx.coroutines.withContext(Dispatchers.Main) {
                allUsers = users
            }
        }
    }
"""

content = content.replace("    // Update Admin credentials and configs from Admin Panel", new_methods + "\n    // Update Admin credentials and configs from Admin Panel")

with open('app/src/main/java/com/example/viewmodel/MainViewModel.kt', 'w') as f:
    f.write(content)
