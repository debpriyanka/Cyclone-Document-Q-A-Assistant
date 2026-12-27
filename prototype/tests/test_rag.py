
import sys
import json
import unittest
from pathlib import Path

import faiss


# Project paths
PROJECT_DIR = Path(__file__).resolve().parents[2]
PROTOTYPE_DIR = PROJECT_DIR / "prototype"
DATA_DIR = PROTOTYPE_DIR / "data"

sys.path.insert(0, str(PROTOTYPE_DIR))

from src.answer_question import generate_answer


class TestCycloneRAG(unittest.TestCase):

    def test_required_files_exist(self):
        """Check that the index and metadata files exist."""

        self.assertTrue((DATA_DIR / "faiss_index.bin").exists())
        self.assertTrue((DATA_DIR / "metadata.json").exists())
        self.assertTrue((DATA_DIR / "chunks.json").exists())
        self.assertTrue((DATA_DIR / "pages.json").exists())

    def test_index_and_metadata_count(self):
        """Check that vector count matches metadata count."""

        index = faiss.read_index(str(DATA_DIR / "faiss_index.bin"))

        with open(DATA_DIR / "metadata.json", "r", encoding="utf-8") as f:
            metadata = json.load(f)

        self.assertEqual(index.ntotal, len(metadata))

    def test_answer_and_citations(self):
        """Check that a relevant question returns an answer and citations."""

        question = (
            "How does centrifugal force separate dust particles "
            "inside a cyclone separator?"
        )

        answer, sources = generate_answer(question)

        self.assertIsInstance(answer, str)
        self.assertTrue(answer.strip())

        self.assertIsInstance(sources, list)
        self.assertTrue(sources)

        print("\nSample answer:")
        print(answer)

        print("\nSource citations:")
        for source in sources:
            print(source)


if __name__ == "__main__":
    unittest.main(verbosity=2)
