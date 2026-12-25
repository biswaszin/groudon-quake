name = "    smth   , is the goat"
print(name.strip()) # strips trailing whitespaces

split_name = name.split()
for word in split_name:
    print(word)


raw_input = "Python iS_fun    "
cleaned = raw_input.strip().lower().replace("_", " ")
print(cleaned)

user = {
    "username" : "Zankuto",
    "age" : 22,
    "skills" : ["Python", "SQL"]
}

# to access it

print(user["username"])
print(user.get("email", "Invalid"))

for k, v in user.items():
    print(f"{k} : {v}")

def skill_checker(u: dict):
    skills_known = u.get("skills", "None");
    for skill in skills_known:
        if (skill.lower() == "python"):
            print("The user knows python")

print("Using skill checker")
skill_checker(user)
