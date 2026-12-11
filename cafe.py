class MenuItem:
    def __init__(self, name, price):
        self.name = name
        self.price = price


class Order:
    def __init__(self, receipt):
        self.receipt = [] # putting the list in the attributes instead of the constructor line makes a class list rather than instance lists

    def add_item(self, item):
        self.receipt.append(item)

    def calculate_taxes(self):
        tax = 0 
        for item in self.receipt:
            tax += item.price * 0.07 # Rather than taking the total of the price of all the lists in the order and finding the total tax, this uses only one loop to caluculate each item's individual tax 
        return tax

    def calculate_total(self):
        total = 0
        for item in self.receipt:
            total += item.price #again, uses a simple loop rather than multiple lines of code to find a total cost
        return total + self.calculate_taxes()

    def print_receipt(self):
        print(f"The total due is {self.calculate_total():.3f}")
        print("CROSSROAD'S CAFE")
        print("----------------")

        for item in self.receipt:
            print(f"{item.name}: ${item.price:.2f}")

        print("----------------")
        print(f"taxes: ${self.calculate_taxes():.2f}")
        print("----------------")
        print(f"Total: ${self.calculate_total():.2f}")
