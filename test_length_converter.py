import unittest
from length_converter import (
    meter_to_km, meter_to_cm, meter_to_feet,
    feet_to_meter, inch_to_meter,
    celsius_to_fahrenheit, fahrenheit_to_celsius,
)

class TestLengthConverter(unittest.TestCase):
    def test_meter_to_km(self):
        self.assertAlmostEqual(meter_to_km(1000), 1.0)

    def test_meter_to_cm(self):
        self.assertAlmostEqual(meter_to_cm(2), 200.0)

    def test_meter_to_feet(self):
        self.assertAlmostEqual(meter_to_feet(1), 3.28084)

    def test_feet_to_meter(self):
        self.assertAlmostEqual(feet_to_meter(3.28084), 1.0)

    def test_celsius_to_fahrenheit(self):
        self.assertAlmostEqual(celsius_to_fahrenheit(0), 32.0)

    def test_fahrenheit_to_celsius(self):
        self.assertAlmostEqual(fahrenheit_to_celsius(32), 0.0)

if __name__ == "__main__":
    unittest.main()