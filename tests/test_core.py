"""Tests para funcionalidad core."""
import unittest
from src.database import init_db
from src.core import add_item, list_items

class TestCore(unittest.TestCase):
    def setUp(self):
        init_db()
    
    def test_add_item(self):
        """Test agregar item."""
        iid = add_item("Test item", "test")
        self.assertIsInstance(iid, int)
        self.assertGreater(iid, 0)

if __name__ == '__main__':
    unittest.main()
