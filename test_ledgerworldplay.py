# test_ledgerworldplay.py
"""
Tests for LedgerWorldPlay module.
"""

import unittest
from ledgerworldplay import LedgerWorldPlay

class TestLedgerWorldPlay(unittest.TestCase):
    """Test cases for LedgerWorldPlay class."""
    
    def test_initialization(self):
        """Test class initialization."""
        instance = LedgerWorldPlay()
        self.assertIsInstance(instance, LedgerWorldPlay)
        
    def test_run_method(self):
        """Test the run method."""
        instance = LedgerWorldPlay()
        self.assertTrue(instance.run())

if __name__ == "__main__":
    unittest.main()
