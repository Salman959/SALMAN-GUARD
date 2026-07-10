import re

with open('app/src/main/java/com/example/MainActivity.kt', 'r') as f:
    content = f.read()

replacement = """                        Text("সেভ করুন (Save Changes)")
                    }
                }
            }
        }"""
content = content.replace('                        Text("সেভ করুন (Save Changes)")\n        item {', replacement + '\n        item {')

with open('app/src/main/java/com/example/MainActivity.kt', 'w') as f:
    f.write(content)
