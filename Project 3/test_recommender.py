import unittest
import numpy as np
import os

from recommender import (
    calculate_cosine_similarity,
    recommend_careers,
    load_dataset,
)


class TestTechStackRecommender(unittest.TestCase):

    def setUp(self):
        # Load the dataset used for testing
        self.db_path = os.path.join(
            os.path.dirname(__file__),
            "raw_skills.csv"
        )
        self.df = load_dataset(self.db_path)

    def test_cosine_similarity(self):
        """Test cosine similarity with a few simple cases."""

        # Same direction
        v1 = np.array([1.0, 2.0, 3.0])
        v2 = np.array([2.0, 4.0, 6.0])

        self.assertAlmostEqual(
            calculate_cosine_similarity(v1, v2),
            1.0,
            places=5,
        )

        # No similarity
        v1 = np.array([1.0, 0.0, 0.0])
        v2 = np.array([0.0, 1.0, 1.0])

        self.assertEqual(
            calculate_cosine_similarity(v1, v2),
            0.0,
        )

        # Zero vectors
        zero = np.array([0.0, 0.0, 0.0])

        self.assertEqual(
            calculate_cosine_similarity(zero, v1),
            0.0,
        )

        self.assertEqual(
            calculate_cosine_similarity(v1, zero),
            0.0,
        )

    def test_dataset_loading(self):
        """Check that the dataset loads correctly."""

        self.assertIn("Role", self.df.columns)
        self.assertIn("Skills", self.df.columns)
        self.assertGreater(len(self.df), 0)

    def test_recommendations(self):
        """Check that recommendations are returned correctly."""

        user_skills = [
            "Python",
            "Cloud Computing",
            "Automation",
        ]

        similarities, idf_dict, vectorizer = recommend_careers(
            user_skills,
            self.df,
        )

        scores = [item[1] for item in similarities]

        # Scores should be sorted
        for i in range(len(scores) - 1):
            self.assertGreaterEqual(scores[i], scores[i + 1])

        # Scores should be between 0 and 1
        for score in scores:
            self.assertTrue(0.0 <= score <= 1.0)

        top_roles = [item[0] for item in similarities[:3]]

        self.assertTrue(
            any(
                role in top_roles
                for role in [
                    "DevOps Engineer",
                    "Cloud Architect",
                ]
            )
        )

    def test_tfidf_weights(self):
        """Check that specific words receive higher IDF values."""

        user_skills = [
            "software",
            "pandas",
            "python",
        ]

        similarities, idf_dict, vectorizer = recommend_careers(
            user_skills,
            self.df,
        )

        self.assertIn("software", idf_dict)
        self.assertIn("pandas", idf_dict)

        software_idf = idf_dict["software"]
        pandas_idf = idf_dict["pandas"]

        self.assertGreater(
            pandas_idf,
            software_idf,
        )

        print(
            f"\n'pandas' IDF = {pandas_idf:.4f}"
        )
        print(
            f"'software' IDF = {software_idf:.4f}"
        )


if __name__ == "__main__":
    unittest.main()