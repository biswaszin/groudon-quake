import random

names = [
    "photo", "report", "notes", "backup", "archive", "img",
    "data", "script", "doc", "video", "track", "README",
    "LICENSE", "Makefile", "my.file.v2", "config.old", "final_v1"
]

extensions = [
    ".jpg", ".JPG", ".Jpg",
    ".png", ".PNG",
    ".pdf", ".PDF",
    ".txt", ".md", ".py", ".cpp",
    ".zip", ".tar.gz",
    ""  # no extension
]

random.seed(42)  # keeps the same 1000 items every run (remove for fresh randomness)

filename_st = []

for i in range(1000):
    base = random.choice(names)
    ext = random.choice(extensions)
    # Mix numbered names with plain names like README
    if base in {"README", "LICENSE", "Makefile"}:
        filename_st.append(f"{base}{ext}")
    else:
        filename_st.append(f"{base}_{i}{ext}")


print("\n")
print("q3") # kinda like hash map
counts = {} # frequency map of the file type
for files in filename_st:
    cleaned_file_name = files.lower().split(".") # split gives me file name in list like
                                                 # meanwhile strip just removes the character
                                                 # we want to remove. like whitespace
    if len(cleaned_file_name) > 1:
        ext = cleaned_file_name[-1]
    else:
        ext = "no extension"

    if ext in counts:
        counts[ext] += 1
    else:
        counts[ext] = 1

for key, value in counts.items():
    print(f"{key} : {value}")

def is_image(name: str) -> bool:
    image_ext = (".jpg", ".jpeg", ".png", ".gif", ".webp", ".bmp")
    return name.lower().endswith(image_ext)

print(is_image("raw.jpEg"))
