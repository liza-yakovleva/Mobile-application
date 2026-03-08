"""
Модуль валідації вхідних даних
"""

from typing import Tuple


def validate_name(name: str) -> Tuple[bool, str]:
    """
    Валідує прізвище та ім'я користувача.
    
    Args:
        name (str): Введене прізвище та ім'я
        
    Returns:
        Tuple[bool, str]: (是否有效, 错误消息)
    """
    if not name.strip():
        return False, "Будь ласка, заповніть ім'я!"
    
    if len(name.strip()) < 3:
        return False, "Ім'я має бути не менше 3 символів!"
    
    return True, ""


def validate_age(age: str) -> Tuple[bool, str]:
    """
    Валідує вік користувача.
    
    Args:
        age (str): Введений вік
        
    Returns:
        Tuple[bool, str]: (Is valid, Error message)
    """
    if not age.strip():
        return False, "Будь ласка, заповніть вік!"
    
    try:
        age_int = int(age.strip())
        if age_int < 10 or age_int > 120:
            return False, "Вік має бути від 10 до 120!"
        return True, ""
    except ValueError:
        return False, "Вік має бути числом!"


def validate_survey_data(name: str, age: str) -> Tuple[bool, str]:
    """
    Комплексна валідація всіх обов'язкових полів.
    
    Args:
        name (str): Ім'я користувача
        age (str): Вік користувача
        
    Returns:
        Tuple[bool, str]: (Is valid, Error message)
    """
    is_valid, error = validate_name(name)
    if not is_valid:
        return False, error
    
    is_valid, error = validate_age(age)
    if not is_valid:
        return False, error
    
    return True, ""
