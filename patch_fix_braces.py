import re

with open('app/src/main/java/com/example/MainActivity.kt', 'r') as f:
    content = f.read()

content = content.replace("""                IconButton(onClick = {
                    viewModel.logout()""",
"""                } // close inner row
                IconButton(onClick = {
                    viewModel.logout()""")

with open('app/src/main/java/com/example/MainActivity.kt', 'w') as f:
    f.write(content)
