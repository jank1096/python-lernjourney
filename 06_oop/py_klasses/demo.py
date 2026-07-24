class Demo:
    class_var = "shared variable!"
    def __init__(self, value):
        self.instance_var = value
        Demo.class_var = "Instance !"


d1 = Demo(100)
d2 = Demo(200)

d1.my_var = "Andere variable in das Object!"

print(d1.__dict__)
print(d2.__dict__)

print(d2.class_var)

print(Demo.__dict__)