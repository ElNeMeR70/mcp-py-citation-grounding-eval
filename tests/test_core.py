import unittest
import core

class TestTool(unittest.TestCase):
    def test_behavior(self):
        self.assertFalse(core.verify_citations('See [1] and [5].', 2)['valid'])

if __name__ == "__main__":
    unittest.main()
