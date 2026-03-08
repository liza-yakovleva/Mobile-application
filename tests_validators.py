"""
Тести для модуля валідації
"""

import unittest
from src.utils.validators import validate_name, validate_age, validate_survey_data


class TestNameValidation(unittest.TestCase):
    """Тести для валідації імені."""
    
    def test_valid_name(self):
        is_valid, error = validate_name("Сергій Іванович")
        self.assertTrue(is_valid)
        self.assertEqual(error, "")
    
    def test_empty_name(self):
        is_valid, error = validate_name("")
        self.assertFalse(is_valid)
        self.assertIn("заповніть ім'я", error)
    
    def test_short_name(self):
        is_valid, error = validate_name("Ім")
        self.assertFalse(is_valid)
        self.assertIn("не менше 3", error)


class TestAgeValidation(unittest.TestCase):
    """Тести для валідації віку."""
    
    def test_valid_age(self):
        is_valid, error = validate_age("25")
        self.assertTrue(is_valid)
        self.assertEqual(error, "")
    
    def test_invalid_age_too_low(self):
        is_valid, error = validate_age("5")
        self.assertFalse(is_valid)
        self.assertIn("від 10 до 120", error)
    
    def test_invalid_age_too_high(self):
        is_valid, error = validate_age("150")
        self.assertFalse(is_valid)
        self.assertIn("від 10 до 120", error)
    
    def test_invalid_age_not_number(self):
        is_valid, error = validate_age("abc")
        self.assertFalse(is_valid)
        self.assertIn("числом", error)


class TestSurveyDataValidation(unittest.TestCase):
    """Тести для комплексної валідації."""
    
    def test_valid_survey_data(self):
        is_valid, error = validate_survey_data("Сергій Іванович", "25")
        self.assertTrue(is_valid)
        self.assertEqual(error, "")
    
    def test_invalid_name_survey(self):
        is_valid, error = validate_survey_data("", "25")
        self.assertFalse(is_valid)
    
    def test_invalid_age_survey(self):
        is_valid, error = validate_survey_data("Сергій Іванович", "5")
        self.assertFalse(is_valid)


if __name__ == "__main__":
    unittest.main()
