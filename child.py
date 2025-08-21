from defaClass import defaClass


class child(defaClass):
    num3=100

    def __init__(self):
        defaClass.__init__(self,1,10)

    def getAllData(self):

        return self.num+self.num2+self.num3
obj1=child()
print(obj1.getAllData())
