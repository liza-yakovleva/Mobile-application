"""
Модель даних для опитування.
Інкапсулює логіку представлення та валідації даних форми.
"""

from dataclasses import dataclass, field
from typing import List
import datetime


@dataclass
class SurveyData:
    """Модель для зберігання результатів опитування."""
    
    user_name: str = ""
    user_age: str = ""
    rating: str = "3"
    technologies: List[str] = field(default_factory=list)
    comments: str = ""
    timestamp: datetime.datetime = field(default_factory=datetime.datetime.now)

    def is_valid(self) -> bool:
        """
        Перевіряє чи дані задовільні для збереження.
        
        Returns:
            bool: True якщо всі обов'язкові поля заповнені
        """
        return bool(self.user_name.strip() and self.user_age.strip())

    def to_string(self) -> str:
        """
        Форматує дані в читабельний текстовий звіт.
        
        Returns:
            str: Форматований звіт для збереження у файл
        """
        timestamp_str = self.timestamp.strftime("%Y-%m-%d %H:%M:%S")
        techs_str = ", ".join(self.technologies) if self.technologies else "Не вказано"
        
        report = (
            f"--- Mobile Report {timestamp_str} ---\n"
            f"Користувач: {self.user_name}, Вік: {self.user_age}\n"
            f"Оцінка: {self.rating}\n"
            f"Технології: {techs_str}\n"
            f"Коментар: {self.comments}\n"
            f"{'='*30}\n"
        )
        return report

    def clear(self):
        """Очищує всі дані моделі."""
        self.user_name = ""
        self.user_age = ""
        self.rating = "3"
        self.technologies = []
        self.comments = ""
        self.timestamp = datetime.datetime.now()
