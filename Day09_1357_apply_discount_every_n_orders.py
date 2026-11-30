
class Cashier:

    def __init__(self, n: int, discount: int, products: list[int], prices: list[int]):
        self.n = n
        self.discount = discount
        self.price_map = dict(zip(products, prices))
        self.count = 0

    def getBill(self, product: list[int], amount: list[int]) -> float:
        self.count += 1

        bill = 0

        for i in range(len(product)):
            bill += self.price_map[product[i]] * amount[i]

        if self.count % self.n == 0:
            bill = bill * (100 - self.discount) / 100

        return float(bill)
