# test_juliajicama.py
"""
Tests for JuliaJicama module.
"""

import unittest
from juliajicama import JuliaJicama

class TestJuliaJicama(unittest.TestCase):
    """Test cases for JuliaJicama class."""
    
    def test_initialization(self):
        """Test class initialization."""
        instance = JuliaJicama()
        self.assertIsInstance(instance, JuliaJicama)
        
    def test_run_method(self):
        """Test the run method."""
        instance = JuliaJicama()
        self.assertTrue(instance.run())

if __name__ == "__main__":
    unittest.main()
