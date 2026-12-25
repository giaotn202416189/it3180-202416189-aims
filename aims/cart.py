MAX_NUMBERS_ORDERED = 20


class Cart:
    """Giỏ hàng chứa tối đa MAX_NUMBERS_ORDERED đĩa DVD."""

    def __init__(self):
        self.items = []

    def add_dvd(self, dvd):
        if len(self.items) >= MAX_NUMBERS_ORDERED:
            print("The cart is almost full")
            return False
        self.items.append(dvd)
        print("Đã thêm đĩa vào giỏ hàng")
        return True

    def remove_dvd(self, dvd):
        if dvd in self.items:
            self.items.remove(dvd)
            print("The disc has been removed")
            return True
        print("The disc is not in the cart")
        return False

    def total_cost(self):
        return sum(item.cost for item in self.items)

    def print_cart(self):
        if not self.items:
            print("The cart is empty")
            return
        
        for dvd in self.items:
            print(dvd)

    def total_cost_with_discount(self, percent):
        # Kiểm tra phần trăm giảm giá hợp lệ
        if not 0 <= percent <= 100:
            raise ValueError("Discount percent must be between 0 and 100")

        # Tính tổng tiền trước khi giảm giá
        total = self.total_cost()

        # Tính tổng tiền sau khi giảm giá
        return total * (1 - percent / 100)

    def sort_by_title(self):
        self.items.sort(key=lambda dvd: dvd.title.lower())

    def sort_by_cost(self):
        self.items.sort(key=lambda dvd: dvd.cost)
