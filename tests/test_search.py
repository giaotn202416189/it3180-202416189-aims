import unittest

from aims.dvd import DigitalVideoDisc
from aims.search import search_by_category


class TestSearch(unittest.TestCase):

    def setUp(self):
        # Tạo dữ liệu DVD dùng chung cho các test
        self.dvds = [
            DigitalVideoDisc("The Lion King", "Animation", "Roger Allers", 87, 19.95),
            DigitalVideoDisc("Star Wars", "Science Fiction", "George Lucas", 124, 24.95),
            DigitalVideoDisc("Aladdin", "Animation", "Ron Clements", 90, 18.99),
            DigitalVideoDisc("The Godfather", "Crime", "Francis Ford Coppola", 175, 20.00)
        ]

    def test_search_by_category(self):
        # Tìm DVD thuộc thể loại Animation
        result = search_by_category(self.dvds, "Animation")

        # Phải tìm được đúng 2 DVD
        self.assertEqual(len(result), 2)

        # Kiểm tra tên các DVD tìm được
        self.assertEqual(
            [dvd.title for dvd in result],
            ["The Lion King", "Aladdin"]
        )

    def test_search_by_category_case_insensitive(self):
        # Tìm kiếm không phân biệt chữ hoa và chữ thường
        result = search_by_category(self.dvds, "animation")

        self.assertEqual(len(result), 2)

    def test_search_by_category_not_found(self):
        # Tìm thể loại không tồn tại
        result = search_by_category(self.dvds, "Horror")

        self.assertEqual(len(result), 0)


if __name__ == "__main__":
    unittest.main()