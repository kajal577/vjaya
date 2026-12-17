import unittest
from sensor_manager import TFminiSParser

def make_frame(distance_cm, strength=100):
    frame = bytearray([0x59, 0x59, distance_cm & 0xFF,
                       (distance_cm >> 8) & 0xFF,
                       strength & 0xFF, (strength >> 8) & 0xFF,
                       0, 0, 0])
    frame[8] = sum(frame[:8]) & 0xFF
    return bytes(frame)

class ParserTests(unittest.TestCase):
    def test_valid_frame(self):
        parser = TFminiSParser(min_strength=20)
        readings = parser.feed(make_frame(250))
        self.assertEqual(len(readings), 1)
        self.assertTrue(readings[0].valid)
        self.assertAlmostEqual(readings[0].distance_m, 2.5)

    def test_bad_checksum_is_ignored(self):
        parser = TFminiSParser()
        frame = bytearray(make_frame(250))
        frame[8] ^= 0xFF
        self.assertEqual(parser.feed(bytes(frame)), [])

    def test_low_strength_is_invalid(self):
        parser = TFminiSParser(min_strength=20)
        readings = parser.feed(make_frame(250, strength=5))
        self.assertEqual(len(readings), 1)
        self.assertFalse(readings[0].valid)

if __name__ == "__main__":
    unittest.main()
