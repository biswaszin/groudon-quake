from pathlib import Path as p

cwd = p.cwd()   # prints the current working directory
home = p.home() # prints the home directory
script_dir = p(__file__).resolve().parent


print(__file__)
print(script_dir)
