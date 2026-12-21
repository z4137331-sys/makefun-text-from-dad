import os

LINE = "HELLO. THIS IS DAD. YOUR MOTHER MADE SOUP. COME GET SOUP. ALSO THE WIFI IS BLINKING. LOVE, DAD"

os.makedirs("/output", exist_ok=True)
with open("/output/entry.txt", "w", encoding="utf-8") as f:
    f.write(LINE)
