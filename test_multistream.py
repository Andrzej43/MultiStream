# test_multistream.py
"""
Tests for MultiStream module.
"""

import unittest
from multistream import MultiStream

class TestMultiStream(unittest.TestCase):
    """Test cases for MultiStream class."""
    
    def test_initialization(self):
        """Test class initialization."""
        instance = MultiStream()
        self.assertIsInstance(instance, MultiStream)
        
    def test_run_method(self):
        """Test the run method."""
        instance = MultiStream()
        self.assertTrue(instance.run())

if __name__ == "__main__":
    unittest.main()
