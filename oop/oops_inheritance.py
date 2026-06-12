from oops import Oops

class Inheritance(Oops):
    child = 100
    def __init__(self, a, b):
        super().__init__(a, b)

    def get_value(self):
        return self.child

    def get_total_sum(self):
        ts = self.child + self.add()
        return ts


cld_obj = Inheritance(5, 10)
print("Child class variable : ", cld_obj.get_value())
print(cld_obj.get_total_sum())