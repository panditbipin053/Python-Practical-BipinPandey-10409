# Name: Bipin Pandey
# Roll No: 10409
# Unit / Question: Unit 1, Q1.2

text = input("Paragraph: ")
password = input("Password: ")
email = input("Email: ")
phone = input("Phone: ")

words = [w.strip(".,!?;:") for w in text.split()]
words = [w for w in words if w]
marks = text.replace("!", ".").replace("?", ".")
sentences = [s for s in marks.split(".") if s.strip()]

print("Words:", len(words), "Sentences:", len(sentences))
print("Uppercase:", sum(c.isupper() for c in text))
print("Lowercase:", sum(c.islower() for c in text))
print("Digits:", sum(c.isdigit() for c in text))
print("Spaces:", text.count(" "))
print("Symbols:", sum(not c.isalnum() and not c.isspace() for c in text))
print("Palindromes:", [w for w in words if len(w) > 1 and w.lower() == w.lower()[::-1]])
print("Reversed words:", " ".join(w[::-1] for w in words))

if "@" in email:
    user, domain = email.split("@", 1)
    print("Masked email:", user[:2] + "***@" + domain)
print("Masked phone:", "*" * max(len(phone) - 4, 0) + phone[-4:])

rules = [
    len(password) >= 10,
    any(c.isupper() for c in password) and any(c.islower() for c in password),
    any(c.isdigit() for c in password),
    any(not c.isalnum() and not c.isspace() for c in password),
    len(password) > 0 and " " not in password,
]
print("Password strength:", sum(rules), "/ 5")
