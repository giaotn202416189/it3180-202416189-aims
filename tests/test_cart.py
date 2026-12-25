import unittest

from aims.cart import Cart
from aims.dvd import DigitalVideoDisc


class TestCart(unittest.TestCase):

    def test_add_dvd_until_full(self):
        cart = Cart()

        # Thêm 20 DVD đầu tiên: tất cả phải thành công
        for i in range(20):
            dvd = DigitalVideoDisc(
                f"DVD {i}",
                "Action",
                "Director",
                120,
                10.0
            )
            self.assertTrue(cart.add_dvd(dvd))

        # DVD thứ 21 phải bị từ chối
        dvd = DigitalVideoDisc(
            "DVD 21",
            "Action",
            "Director",
            120,
            10.0
        )

        self.assertFalse(cart.add_dvd(dvd))
        self.assertEqual(len(cart.items), 20)

    def test_total_cost_with_discount(self):
        cart = Cart()

        dvd = DigitalVideoDisc(
            "DVD 1",
            "Action",
            "Director",
            120,
            100.0
        )
        cart.add_dvd(dvd)

        # Tổng tiền 100, giảm giá 20% phải còn 80
        self.assertEqual(cart.total_cost_with_discount(20), 80.0)


    def test_discount_percent_over_100(self):
        cart = Cart()

        dvd = DigitalVideoDisc(
            "DVD 1",
            "Action",
            "Director",
            120,
            100.0
        )
        cart.add_dvd(dvd)

        # Phần trăm giảm giá trên 100 phải báo lỗi
        with self.assertRaises(ValueError):
            cart.total_cost_with_discount(150)

    def test_sort_by_title(self):
        cart = Cart()

        cart.add_dvd(DigitalVideoDisc("Star Wars", cost=20.0))
        cart.add_dvd(DigitalVideoDisc("Aladdin", cost=15.0))
        cart.add_dvd(DigitalVideoDisc("The Lion King", cost=25.0))

        cart.sort_by_title()

        titles = [dvd.title for dvd in cart.items]

        self.assertEqual(
            titles,
            ["Aladdin", "Star Wars", "The Lion King"]
        )

    def test_sort_by_cost(self):
        cart = Cart()

        cart.add_dvd(DigitalVideoDisc("Star Wars", cost=20.0))
        cart.add_dvd(DigitalVideoDisc("Aladdin", cost=15.0))
        cart.add_dvd(DigitalVideoDisc("The Lion King", cost=25.0))

        cart.sort_by_cost()

        costs = [dvd.cost for dvd in cart.items]

        self.assertEqual(costs, [15.0, 20.0, 25.0])


if __name__ == "__main__":
    unittest.main()