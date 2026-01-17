import unittest
from read_song import read_line

class TestReadSong(unittest.TestCase):
    def test_read_first_line(self):
        self.assertEqual(read_line(1), "On the first day of Christmas")

    def test_read_second_line(self):
        self.assertEqual(read_line(2), "My true love gave to me:")

    def test_read_third_line(self):
        self.assertEqual(read_line(3), "A partridge in a pear tree.")

    def test_read_fourth_line(self):
        self.assertEqual(read_line(4), "On the second day of Christmas")

    def test_read_sixth_line(self):
        self.assertEqual(read_line(6), "Two turtle doves and")

    def test_out_of_range(self):
        self.assertEqual(read_line(0), "Line number out of range")
        # Assuming there are more than 100 lines, but to test high number
        self.assertEqual(read_line(1000), "Line number out of range")

if __name__ == '__main__':
    unittest.main()