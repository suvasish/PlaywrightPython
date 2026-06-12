class Oops(object):
    num = 1
    def __init__(self, a, b):
        self.a, self.b = a, b

    def get_value(self):
        return self.a, self.b

    def add(self):
        return self.a + self.b

# oops_obj = Oops(5, 5)
# print(oops_obj.get_value())
# print("Value of A:", oops_obj.get_value()[0], "Value of B:", oops_obj.get_value()[1])
# print("a + b = ", oops_obj.add())