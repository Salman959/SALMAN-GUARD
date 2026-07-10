import re

with open('app/src/main/java/com/example/MainActivity.kt', 'r') as f:
    content = f.read()

old_applock = '''            Button(
                onClick = {
                    val success = viewModel.unlockAppWithCode(inputCode)
                    if (success) {
                        Toast.makeText(context, "আনলক সফল হয়েছে!", Toast.LENGTH_SHORT).show()
                    } else {
                        errorMessage = "ভুল অ্যাক্সেস কোড! আবার চেষ্টা করুন।"
                    }
                },
                modifier = Modifier
                    .fillMaxWidth()
                    .height(50.dp),
                shape = RoundedCornerShape(8.dp)
            ) {
                Text("Verify & Open", fontSize = 16.sp, fontWeight = FontWeight.Bold)
            }

            Spacer(modifier = Modifier.height(48.dp))'''

new_applock = '''            Button(
                onClick = {
                    val success = viewModel.unlockAppWithCode(inputCode)
                    if (success) {
                        Toast.makeText(context, "আনলক সফল হয়েছে!", Toast.LENGTH_SHORT).show()
                    } else {
                        errorMessage = "ভুল অ্যাক্সেস কোড! আবার চেষ্টা করুন।"
                    }
                },
                modifier = Modifier
                    .fillMaxWidth()
                    .height(50.dp),
                shape = RoundedCornerShape(8.dp)
            ) {
                Text("Verify & Open", fontSize = 16.sp, fontWeight = FontWeight.Bold)
            }

            Spacer(modifier = Modifier.height(16.dp))

            OutlinedButton(
                onClick = {
                    try {
                        val intent = android.content.Intent(android.content.Intent.ACTION_VIEW, android.net.Uri.parse(viewModel.emergencyLink))
                        context.startActivity(intent)
                    } catch (e: Exception) {
                        Toast.makeText(context, "Invalid link", Toast.LENGTH_SHORT).show()
                    }
                },
                modifier = Modifier
                    .fillMaxWidth()
                    .height(50.dp),
                shape = RoundedCornerShape(8.dp)
            ) {
                Icon(imageVector = Icons.Default.Info, contentDescription = "Emergency Get Code")
                Spacer(modifier = Modifier.width(8.dp))
                Text("Emergency Get Code", fontSize = 16.sp, fontWeight = FontWeight.Bold)
            }

            Spacer(modifier = Modifier.height(32.dp))'''

content = content.replace(old_applock, new_applock)

with open('app/src/main/java/com/example/MainActivity.kt', 'w') as f:
    f.write(content)

