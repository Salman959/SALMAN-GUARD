import re

with open('app/src/main/java/com/example/MainActivity.kt', 'r') as f:
    content = f.read()

# Remove the whole Card for App Lock in AdminPanelScreen
# First, let's find the card text to see where to cut
card_start = content.find('text = "অ্যাপ লক সিকিউরিটি (App Lock)"')
# We know it's in an `item { Card(...) }` block. We should remove the switch.
