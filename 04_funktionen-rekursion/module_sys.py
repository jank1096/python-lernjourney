import sys

#print(len(sys.argv))

#print(sys.argv[1])

# -u admin, user

for i, inp in enumerate(sys.argv):
    if inp == '-u':
        if sys.argv[i+1] in ["admin","user"]:
            if sys.argv[i+1] == "admin":
                print("Youre the Admin!")
            elif sys.argv[i+1] == "user":
                print("Youre just a user!")
            else:
                print("how are you!?")

sys.exit()