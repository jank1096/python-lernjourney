# Decorators
# higher-order function

# DRY (Don't Repeat Yourself)

# def simple_decorator(function):
#     print(f"Wir werden {function.__name__} aufrufen")
#     return function


# @simple_decorator
# def sayHello():
#     print("Hello World!")


# sayHello()

def requires_admin(func):
    def wrapper(user_role, *args,**kwargs):
        if user_role != "admin":
            print("Access Denied: Admin privileges required.")
            return
        return func(user_role, *args, **kwargs)
    return wrapper

@requires_admin
def delete_database(user_role):
    print("Database deleted successfully.")

delete_database("guest")
delete_database("user")
delete_database("admin")