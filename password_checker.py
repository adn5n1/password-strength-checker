password = input("Enter a password: ")

has_upper = False
has_lower = False
has_number = False
has_symbol = False

symbols = "!@#$%^&*()-_=+[]{};:'\",.<>?/\\|`~"

for char in password:
    if char.isupper():
        has_upper = True
    elif char.islower():
        has_lower = True
    elif char.isdigit():
        has_number = True
    elif char in symbols:
        has_symbol = True

score = 0

if len(password) >= 12:
    print("Length: good")
    score += 1
else:
    print("Length: too short (12+ characters recommended)")

if has_upper:
    print("Uppercase: yes")
    score += 1
else:
    print("Uppercase: missing")

if has_lower:
    print("Lowercase: yes")
    score += 1
else:
    print("Lowercase: missing")

if has_number:
    print("Number: yes")
    score += 1
else:
    print("Number: missing")

if has_symbol:
    print("Symbol: yes")
    score += 1
else:
    print("Symbol: missing")

print("\nPassword strength:")

if score <= 2:
    print("WEAK")
elif score == 3 or score == 4:
    print("MEDIUM")
else:
    print("STRONG")