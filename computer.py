class computer:
    def __init__(self):
        self.__maxprice = 1800

    def sell(self):
        print("selling price: {}".format(self.__maxprice))

    def setmaxprice(self, price):
        self.__maxprice = price

D = computer()
D.sell()

D.__maxprice = 2500
D.sell()

D.setmaxprice(2500)
D.sell()
