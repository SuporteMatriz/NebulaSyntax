# test_nebulasyntax.py
"""
Tests for NebulaSyntax module.
"""

import unittest
from nebulasyntax import NebulaSyntax

class TestNebulaSyntax(unittest.TestCase):
    """Test cases for NebulaSyntax class."""
    
    def test_initialization(self):
        """Test class initialization."""
        instance = NebulaSyntax()
        self.assertIsInstance(instance, NebulaSyntax)
        
    def test_run_method(self):
        """Test the run method."""
        instance = NebulaSyntax()
        self.assertTrue(instance.run())

if __name__ == "__main__":
    unittest.main()
