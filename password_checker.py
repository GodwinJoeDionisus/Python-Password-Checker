import re

password = input("Enter a password to check its strength: ")

issues = []

if len(password) < 8:
    issues.append("Password should be at least 8 characters long")

if not re.search("[A-Z]", password):
    issues.append("Password should include at least one uppercase letter")

if not re.search("[a-z]", password):
    issues.append("Password should include at least one lowercase letter")

if not re.search("[0-9]", password):
    issues.append("Password should include at least one number")

if not re.search("[!@#$%^&*(),.?\":{}|<>]", password):
    issues.append("Password should include at least one special character")

if len(issues) == 0:
    print("\nPassword Strength: STRONG")
else:
    print("\nPassword Strength: WEAK")
    print("Suggestions to improve your password:")

    for issue in issues:
        print("- " + issue)