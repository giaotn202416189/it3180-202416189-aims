
import unittest

from aims.dvd import DigitalVideoDisc
from aims.search import search_by_category, search_by_title


class TestSearch(unittest.TestCase):

    def setUp(self):
        self.dvds = [
            DigitalVideoDisc(
                "The Lion King", "Animation", "Roger Allers", 87, 19.95
            ),
            DigitalVideoDisc(
                "Star Wars", "Science Fiction", "George Lucas", 124, 24.95
            ),
            DigitalVideoDisc(
                "Aladdin", "Animation", "Ron Clements", 90, 18.99
            ),
            DigitalVideoDisc(
                "The Godfather", "Crime", "Francis Ford Coppola", 175, 20.00
            )
        ]

    # Search by category

    def test_search_by_category(self):
        result = search_by_category(self.dvds, "Animation")

        self.assertEqual(len(result), 2)
        self.assertEqual(
            [dvd.title for dvd in result],
            ["The Lion King", "Aladdin"]
        )

    def test_search_by_category_case_insensitive(self):
        result = search_by_category(self.dvds, "animation")

        self.assertEqual(len(result), 2)

    def test_search_by_category_not_found(self):
        result = search_by_category(self.dvds, "Horror")

        self.assertEqual(len(result), 0)

    # Search by title

    def test_search_by_title_exact_match(self):
        result = search_by_title(self.dvds, "The Lion King")

        self.assertEqual(len(result), 1)
        self.assertEqual(result[0].title, "The Lion King")

    def test_search_by_title_partial_match(self):
        result = search_by_title(self.dvds, "Lion")

        self.assertEqual(len(result), 1)
        self.assertEqual(result[0].title, "The Lion King")

    def test_search_by_title_case_insensitive(self):
        result = search_by_title(self.dvds, "lion")

        self.assertEqual(len(result), 1)
        self.assertEqual(result[0].title, "The Lion King")

    def test_search_by_title_not_found(self):
        result = search_by_title(self.dvds, "Titanic")

        self.assertEqual(len(result), 0)

    def test_search_by_title_empty_keyword(self):
        result = search_by_title(self.dvds, "")

        self.assertEqual(len(result), 4)


if __name__ == "__main__":
    unittest.main()
