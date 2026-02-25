class Person(object):
    def __init__(self,name,IDNUMBER):
        self.name=name
        self.IDNUMBER=IDNUMBER
    def display(self):
        print(self.name)
        print(self.IDNUMBER)
class Employee(Person):
    def __init__(self,name,IDNUMBER,salary,post):
        self.salary = salary
        self.post = post
        Person.__init__(self,name,IDNUMBER)
a = Employee('RAAHUL',1234567,7654321,'intern')
a.display()