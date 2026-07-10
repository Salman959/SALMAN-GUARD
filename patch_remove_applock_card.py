import re

with open('app/src/main/java/com/example/MainActivity.kt', 'r') as f:
    content = f.read()

# I will find the item { Card( ... App Lock ...) } and remove it
applock_card_pattern = re.compile(
    r"        item \{\s+Card\([\s\S]*?text = \"অ্যাপ লক সিকিউরিটি \(App Lock\)\"[\s\S]*?Switch\([\s\S]*?\}\s+\)\s+\}\s+\}\s+\}",
    re.MULTILINE
)

content = applock_card_pattern.sub("", content)

with open('app/src/main/java/com/example/MainActivity.kt', 'w') as f:
    f.write(content)
