import unittest
from datetime import date
from types import SimpleNamespace

from pydantic import ValidationError

from core.recommendation import peak_workload
from schemas.recommendation import RecommendationRequest


class RecommendationTests(unittest.TestCase):

    def test_valid_request(self):
        request = RecommendationRequest(
            query="Find a Python developer",
            required_skill_ids=[1],
            start_date=date(2027, 1, 1),
            end_date=date(2027, 1, 31),
        )

        self.assertEqual(request.required_skill_ids, [1])

    def test_empty_query(self):
        with self.assertRaises(ValidationError):
            RecommendationRequest(
                query="",
                required_skill_ids=[1],
                start_date=date(2027, 1, 1),
                end_date=date(2027, 1, 31),
            )

    def test_invalid_date_range(self):
        with self.assertRaises(ValidationError):
            RecommendationRequest(
                query="Find a Python developer",
                required_skill_ids=[1],
                start_date=date(2027, 1, 31),
                end_date=date(2027, 1, 1),
            )

    def test_duplicate_skills(self):
        with self.assertRaises(ValidationError):
            RecommendationRequest(
                query="Find a Python developer",
                required_skill_ids=[1, 1],
                start_date=date(2027, 1, 1),
                end_date=date(2027, 1, 31),
            )

    def test_peak_workload(self):
        allocations = [
            SimpleNamespace(
                start_date=date(2027, 1, 1),
                end_date=date(2027, 1, 20),
                workload_percentage=40,
            ),
            SimpleNamespace(
                start_date=date(2027, 1, 10),
                end_date=date(2027, 1, 31),
                workload_percentage=30,
            ),
        ]

        result = peak_workload(
            allocations,
            date(2027, 1, 1),
            date(2027, 1, 31),
        )

        self.assertEqual(result, 70)


if __name__ == "__main__":
    unittest.main()