class website:
    def __init__(self,product_name,price,quantity):
        self.product_name = product_name
        self.price = price
        self.quantity = quantity
    def total_cost(self):
        print("The total cost of your purchase is ", self.price * self.quantity)
    def apply_discount(self,disocunt):
        self.disount = disocunt
        print("The new cost of your purchase is ",  (self.price * self.quantity) * (disocunt / 100))
        


C1 = website("Hairdye",10,2)
C1.total_cost()
C1.apply_discount(50)