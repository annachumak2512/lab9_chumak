import random
import string
def generate_password(length):
    letters = string.ascii_lowercase
    password = "".join(random.choice(letters) for _ in range(length))
    print(password)
generate_password(5)
generate_password(8) 
generate_password(12)