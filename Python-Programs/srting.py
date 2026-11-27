text = input("Enter a string:")

reverse = text[::-1]
copy_string= text[:]

print("Original Srting:", text)
print("Reversed String:", reverse)
print(copy_string)

#string 2
text = "Python" 
print(text[::1])
print(text[::2])
print(text[::-1])
print(text[::-2])

#string using join
text = input("Enter a string: ")

reverse =" ".join(reversed(text))

print("Original String:", text)
print("Reversed String:", reverse)

#string using addition 
msg ="Welcome to python"
name ="Ram"

Fin_msg= msg + name 
print(Fin_msg)

#string using length calculation 
msg = "Hello my name is GAurav and I am learning Python"
print(len(msg))

#letters in vertical string 
msg = "Welcome"
for letter in msg:
  print(letter)
