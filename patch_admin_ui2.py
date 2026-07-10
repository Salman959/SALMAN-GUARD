import re

with open('app/src/main/java/com/example/MainActivity.kt', 'r') as f:
    content = f.read()

old_inputs = r"""                    OutlinedTextField\(
                        value = passwordInput,
                        onValueChange = \{ passwordInput = it \},
                        label = \{ Text\("নতুন অ্যাডমিন পাসওয়ার্ড"\) \},
                        singleLine = true,
                        modifier = Modifier.fillMaxWidth\(\),
                        shape = RoundedCornerShape\(8.dp\)
                    \)

                    Spacer\(modifier = Modifier.height\(24.dp\)\)"""

new_inputs = """                    OutlinedTextField(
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
                        label = { Text("ইমার্জেন্সি লিঙ্ক (Emergency Get Code Link)") },
                        singleLine = true,
                        modifier = Modifier.fillMaxWidth(),
                        shape = RoundedCornerShape(8.dp)
                    )

                    Spacer(modifier = Modifier.height(24.dp))"""

content = re.sub(old_inputs, new_inputs, content, flags=re.MULTILINE)

with open('app/src/main/java/com/example/MainActivity.kt', 'w') as f:
    f.write(content)
