import random
import string
def password_generation(l,use_symbols):
    group=[string.ascii_letters,string.digits]
    if use_symbols:
        group.append(string.punctuation)

    password=[random.choice(c) for c in group]
    pool="".join(group)

    for i in range(l-len(password)):
        password.append(random.choice(pool))

    random.shuffle(password)
    return "".join(password)

l=int(input("enter the length of password:"))
if(l<4):
    print("length of password is too short")
choice=input("Include symbols? (yes/no): ").strip().lower()
use_symbol=(choice=="yes")
print("your password is: ",password_generation(l,use_symbol))


