class Cashier:

    def __init__(self, n: int, discount: int, products: list[int], prices: list[int]):
        self.n = n
        self.discount = discount
        self.products = products
        self.prices = prices
        self.counter = 0

    def getBill(self, product: list[int], amount: list[int]) -> float:
        self.counter = self.counter + 1
        cur = 0

        for i in range(len(product)):
            cur += self.prices[self.products.index(product[i])] * amount[i]

        if self.counter == self.n:
            self.counter = 0
            return cur * ((100 - self.discount) / 100)
        return cur


# Your Cashier object will be instantiated and called as such:
# obj = Cashier(n, discount, products, prices)
# param_1 = obj.getBill(product,amount)