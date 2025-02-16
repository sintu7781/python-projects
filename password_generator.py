import random
import string

pass_len = int(input("Enter length of password : "))
charValue = string.digits + string.ascii_lowercase + string.punctuation + string.ascii_uppercase
password = ""
for i in range(pass_len) :
    print(random.choice(charValue),end="")

