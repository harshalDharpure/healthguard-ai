import unittest
from demo import run

class DemoTests(unittest.TestCase):
    def test_scenarios(self):
        self.assertFalse(run('routine')['possible_impact'])
        self.assertTrue(run('impact')['possible_impact'])

    def test_invalid(self):
        with self.assertRaises(ValueError):
            run("unknown")

if __name__ == "__main__": unittest.main()
