password = input("Enter Password: ")

score = 0

if len(password) >= 8:
    score += 1

has_upper = False
has_lower = False
has_digit = False
has_special = False

for ch in password:
    if 'A' <= ch <= 'Z':
        has_upper = True
    elif 'a' <= ch <= 'z':
        has_lower = True
    elif '0' <= ch <= '9':
        has_digit = True
    else:
        has_special = True

if has_upper:
    score += 1
if has_lower:
    score += 1
if has_digit:
    score += 1
if has_special:
    score += 1

if score <= 2:
    print("Password Strength: Weak")
elif score <= 4:
    print("Password Strength: Medium")
else:
    print("Password Strength: Strong")
