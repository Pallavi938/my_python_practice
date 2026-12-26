customers = [
    "  PALLAVI@GMAIL.COM ",
    " RAHUL@YAHOO.COM  ",
    " Sneha@GMAIL.COM "
]
gmail_count = 0

for email in customers:
    clean_email = email.strip().lower()
    print(clean_email)

    if clean_email.endswith("@gmail.com"):
        gmail_count += 1

print("Gmail customers:", gmail_count)