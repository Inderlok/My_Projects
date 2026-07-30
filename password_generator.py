import random
import string
UPPER=string.ascii_letters
digits="1234567890"
SYMBOLS="!@#$%^&*()_+"
password="" 
for i in range(3):
    password+=random.choice(UPPER)
    password+=random.choice(digits)
    password+=random.choice(SYMBOLS)
list_password=list(password)
random.shuffle(list_password)
password="".join(list_password)
print(password)