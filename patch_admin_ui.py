import re

with open('app/src/main/java/com/example/MainActivity.kt', 'r') as f:
    content = f.read()

content = content.replace(
'''    var emailInput by remember { mutableStateOf(viewModel.adminEmail) }
    var passwordInput by remember { mutableStateOf(viewModel.adminPassword) }''',
'''    var emailInput by remember { mutableStateOf(viewModel.adminEmail) }
    var passwordInput by remember { mutableStateOf(viewModel.adminPassword) }
    var emergencyLinkInput by remember { mutableStateOf(viewModel.emergencyLink) }'''
)

old_inputs = '''                    OutlinedTextField(
                        value = passwordInput,
                        onValueChange = { passwordInput = it },
                        label = { Text("নতুন অ্যাডমিন পাসওয়ার্ড") },
                        singleLine = true,
                        modifier = Modifier.fillMaxWidth(),
                        shape = RoundedCornerShape(8.dp)
                    )
                    Spacer(modifier = Modifier.height(24.dp))'''

new_inputs = '''                    OutlinedTextField(
                        value = passwordInput,
                        onValueChange = { passwordInput = it },
                        label = { Text("নতুন অ্যাডমিন পাসওয়ার্ড") },
                        singleLine = true,
                        modifier = Modifier.fillMaxWidth(),
                        shape = RoundedCornerShape(8.dp)
                    )
                    Spacer(modifier = Modifier.height(12.dp))
                    OutlinedTextField(
                        value = emergencyLinkInput,
                        onValueChange = { emergencyLinkInput = it },
                        label = { Text("App Lock Emergency Link") },
                        singleLine = true,
                        modifier = Modifier.fillMaxWidth(),
                        shape = RoundedCornerShape(8.dp)
                    )
                    Spacer(modifier = Modifier.height(24.dp))'''

content = content.replace(old_inputs, new_inputs)

old_save = '''                                viewModel.updateAdminConfig(
                                    newEmail = emailInput.trim(),
                                    newPassword = passwordInput.trim(),
                                    newIsLocked = viewModel.isAppLocked // keeping it unchanged for now, but not from input
                                )'''

new_save = '''                                viewModel.updateAdminConfig(
                                    newEmail = emailInput.trim(),
                                    newPassword = passwordInput.trim(),
                                    newIsLocked = viewModel.isAppLocked,
                                    newEmergencyLink = emergencyLinkInput.trim()
                                )'''

content = content.replace(old_save, new_save)

with open('app/src/main/java/com/example/MainActivity.kt', 'w') as f:
    f.write(content)

