# try:
#     print(1+"1")
# except TypeError as e:
#     print(f"2: Da lief was schief: {e}")


try:
    print(1+"1")
except Exception as e:
    print(f"1: Da lief was schief: {e}")
except TypeError as e:
    print(f"2: Da lief was schief: {e}")

