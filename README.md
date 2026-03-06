# Password Strength Checker

A Python-based tool that analyzes password strength and provides recommendations to create stronger and more secure passwords.

---

## Project Overview

Password security is an important part of cybersecurity. Weak passwords are one of the most common causes of security breaches.

This project demonstrates how password strength can be evaluated using Python by checking common password security rules such as length, character variety, and complexity.

The program analyzes a password and provides suggestions to improve it if it does not meet recommended security standards.

---

## Features

- Checks password strength
- Detects weak passwords
- Suggests improvements for stronger passwords
- Uses regular expressions for pattern matching
- Beginner-friendly cybersecurity project

---

## Technologies Used

- Python
- Regular Expressions (re module)

---

## How It Works

The script evaluates a password based on the following security rules:

- Minimum password length (8 characters)
- At least one uppercase letter
- At least one lowercase letter
- At least one number
- At least one special character

If the password does not meet these requirements, the program provides suggestions to improve it.

---

## Example Output

```
Enter a password to check its strength: password

Password Strength: WEAK
Suggestions to improve your password:
- Password should be at least 8 characters long
- Password should include at least one uppercase letter
- Password should include at least one number
- Password should include at least one special character
```

Example of a strong password:

```
Enter a password to check its strength: P@ssword123

Password Strength: STRONG
```

---

## Project Structure

```
PasswordChecker/
│
├── password_checker.py
└── README.md
```

---

## Installation

Make sure Python is installed on your system.

Check Python version:

```
python --version
```

No additional libraries are required for this project.

---

## Usage

Run the script:

```
python password_checker.py
```

Enter a password when prompted and the program will evaluate its strength.

---

## Example Use Cases

- Learning password security concepts
- Understanding password strength validation
- Cybersecurity education
- Demonstrating authentication security concepts

---

## Disclaimer

This project is created for **educational purposes only**.  
It demonstrates basic password security principles.

---

## Author

Godwin Joe Dionisus  
Cybersecurity | Networking | Ethical Hacking
