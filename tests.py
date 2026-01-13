import unittest
import subprocess
import sys
from io import StringIO
from morse_decoder import decode_morse

class TestMorseDecoder(unittest.TestCase):
    def test_example_1(self):
        # The example from the PDF: _.__.
        # Expected output includes KN, KTE, etc.
        input_str = "_.__."
        results = decode_morse(input_str)
        self.assertIn("KN", results)
        self.assertIn("KTE", results)
        self.assertIn("NG", results)
        self.assertIn("YE", results)
        
        # Verify alphabetized
        self.assertEqual(results, sorted(results))
        
    def test_example_2(self):
        # The other example from PDF text: "__.._...__" is "GREAT"
        input_str = "__.._...__"
        results = decode_morse(input_str)
        self.assertIn("GREAT", results)
        self.assertIn("GAEEAT", results)
        
    def test_empty(self):
        self.assertEqual(decode_morse(""), [""])
        
    def test_single_dot(self):
        # . -> E
        self.assertEqual(decode_morse("."), ["E"])
        
    def test_all_E(self):
        # ... -> EEE, EI, IE, S
        results = decode_morse("...")
        expected = sorted(["EEE", "EI", "IE", "S"])
        self.assertEqual(results, expected)

if __name__ == '__main__':
    unittest.main()
