import os

LINE = "HELLO SON. I AM TEXTING NOW. THE CAT IS ON THE ROOF AGAIN. BRING THE LADDER SUNDAY. ALSO I LOVE YOU. DO NOT TELL YOUR MOTHER. DAD"

os.makedirs("/output", exist_ok=True)
with open("/output/entry.txt", "w", encoding="utf-8") as f:
    f.write(LINE)
