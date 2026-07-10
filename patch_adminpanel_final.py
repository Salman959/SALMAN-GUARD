import re

with open('app/src/main/java/com/example/MainActivity.kt', 'r') as f:
    content = f.read()

# Replace the updateAdminConfig call
content = content.replace("""                                viewModel.updateAdminConfig(
                                    newEmail = emailInput.trim(),
                                    newPassword = passwordInput.trim(),
                                    newIsLocked = isAppLockedInput
                                )""",
"""                                viewModel.updateAdminConfig(
                                    newEmail = emailInput.trim(),
                                    newPassword = passwordInput.trim(),
                                    newIsLocked = viewModel.isAppLocked // keeping it unchanged for now, but not from input
                                )""")

# Remove the isAppLockedInput variable
content = content.replace("""    var isAppLockedInput by remember { mutableStateOf(viewModel.isAppLocked) }""", "")

with open('app/src/main/java/com/example/MainActivity.kt', 'w') as f:
    f.write(content)
