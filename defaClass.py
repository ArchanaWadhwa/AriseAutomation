class defaClass():
    num=100

    def __init__(self,num1,num2):
         self.num1=num1
         self.num2=num2


    def sum(self):
        print(self.num1+self.num2)

obj=defaClass(2,5)
obj.sum()
