import unittest
from recursiveReversal import reverseString

class TestStringReversal (unittest.TestCase):
    def testRegular1(self):
        self.assertEqual(reverseString("hello"),"olleh")
    
    def testRegular2(self):
        self.assertEqual(reverseString("12345"),"54321")

    def testRegular3(self):
        self.assertEqual(reverseString("1111"),"1111")
    
    def testEdge1(self):
        self.assertEqual(reverseString(""),"")
    
    def testEdge2(self):
        self.assertEqual(reverseString("!<>?"),"?><!")
    
    def testEdge3(self):
        self.assertEqual(reverseString(12345), "Input must be a string")

if __name__ == "__main__":
    unittest.main()