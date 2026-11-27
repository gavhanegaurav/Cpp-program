secret_message = input("Enter the secret message: ")
coded_message = input("Enter the coded message: ")

if secret_message in coded_message:
    print("Secret message is present in the coded message.")
else:
    print("Secret message is not present in the coded message.")