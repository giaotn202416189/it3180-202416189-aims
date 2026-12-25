import unittest

from aims.dvd import DigitalVideoDisc
from aims.search import search_by_title


class TestSearch(unittest.TestCase):

    def setUp(self):
        # Tạo danh sách DVD dùng chung cho các test
        self.dvds = [
            DigitalVideoDisc(
                "The Lion King",
                "Animation",
                "Roger Allers",
                87,
                19.95
            ),
            DigitalVideoDisc(
                "Star Wars",
                "Science Fiction",
                "George Lucas",
                124,
                24.95
            ),
            DigitalVideoDisc(
                "Aladdin",
                "Animation",
                "Ron Clements",
                90,
                18.99
            )
        ]

    def test_search_by_title_exact_match(self):
        # Tìm kiếm bằng toàn bộ tiêu đề
        result = search_by_title(self.dvds, "The Lion King")

        self.assertEqual(len(result), 1)
        self.assertEqual(result[0].title, "The Lion King")

    def test_search_by_title_partial_match(self):
        # Tìm kiếm bằng một phần tiêu đề
        result = search_by_title(self.dvds, "Lion")

        self.assertEqual(len(result), 1)
        self.assertEqual(result[0].title, "The Lion King")

    def test_search_by_title_case_insensitive(self):
        # Tìm kiếm bằng chữ thường
        result = search_by_title(self.dvds, "lion")

        self.assertEqual(len(result), 1)
        self.assertEqual(result[0].title, "The Lion King")

    def test_search_by_title_not_found(self):
        # Tìm kiếm tiêu đề không tồn tại
        result = search_by_title(self.dvds, "Titanic")

        self.assertEqual(len(result), 0)

    def test_search_by_title_empty_keyword(self):
        # Từ khóa rỗng sẽ khớp với tất cả DVD
        result = search_by_title(self.dvds, "")

        self.assertEqual(len(result), 3)


if __name__ == "__main__":
    unittest.main()