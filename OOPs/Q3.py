# create a class "programmer" for storing information of few programing of few programmers
# working at microsoft.abs

class programmer:
    company = "microsoft"
    def __init__(self,name,salary,pin):
        self.name = name
        self.salary = salary
        self.pin = pin



p  = programmer("Nitin",120000,414204)
print(p.name,p.salary,p.pin,p.company)

o = programmer("Roahn",120000,414204)
print(o.name,o.company,o.salary,o.pin)