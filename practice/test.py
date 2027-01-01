from pathlib import Path as p
import shutil

cwd = p.cwd()   # prints the current working directory
home = p.home() # prints the home directory

working_dir = home / "personal" / "groudon-quake"
sandbox_dir = working_dir / "prac" / "sandbox"
noita_dir = sandbox_dir / "noita"

star_pic_path = sandbox_dir / "star.jpg"

missing_pic = sandbox_dir / "ghost.jpg"

print("listing of a folder")

for file in sandbox_dir.iterdir():
    print(file.name)
    print(file.stem)
    print(file.suffix)
    if (file.is_file()):
        print("it's a file\n")
    else:
        print("it's a dir\n")

print(f"Creating a directory: {noita_dir.name}")
noita_dir.mkdir(exist_ok=True)

try:
    print("moving the star pic into the noita folder")
    shutil.move(star_pic_path, noita_dir)
except shutil.Error:
    print(f"Already moved! {star_pic_path.name}.")

try:
    shutil.move(missing_pic, noita_dir)
except FileNotFoundError:
    print(f"Skipping {missing_pic.name} - file does not exist.")
