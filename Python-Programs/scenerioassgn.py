#  Email Keyword Checker

email_message = input("Enter the email message: ")
keyword = input("Enter the keyword: ")

if keyword in email_message:
    print("Keyword is present in the email.")
else:
    print("Keyword is not present in the email.")