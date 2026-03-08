"""
Модуль для роботи з файловою системою.
Забезпечує сохранение даних с правильної кодировкой.
"""

from pathlib import Path
from typing import Optional
import logging


class FileHandler:
    """Обробляє операції читання та запису файлів."""
    
    def __init__(self, filename: str, encoding: str = "utf-8"):
        """
        Ініціалізує обробник файлів.
        
        Args:
            filename (str): Назва файлу для збереження
            encoding (str): Кодування файлу (за замовчуванням UTF-8)
        """
        self.filename = Path(filename)
        self.encoding = encoding
        self.logger = logging.getLogger(__name__)
    
    def append_data(self, content: str) -> bool:
        """
        Додає контент до кінця файлу.
        
        Args:
            content (str): Контент для добавлення
            
        Returns:
            bool: True якщо успішно, False якщо помилка
        """
        try:
            with open(self.filename, "a", encoding=self.encoding) as f:
                f.write(content)
            self.logger.info(f"Data successfully saved to {self.filename}")
            return True
        except IOError as e:
            self.logger.error(f"Error writing to file {self.filename}: {e}")
            return False
        except Exception as e:
            self.logger.error(f"Unexpected error: {e}")
            return False
    
    def read_data(self) -> Optional[str]:
        """
        Читає весь контент з файлу.
        
        Returns:
            Optional[str]: Контент файлу або None якщо помилка
        """
        try:
            if self.filename.exists():
                with open(self.filename, "r", encoding=self.encoding) as f:
                    return f.read()
            return None
        except IOError as e:
            self.logger.error(f"Error reading file {self.filename}: {e}")
            return None
    
    def file_exists(self) -> bool:
        """
        Перевіряє чи файл існує.
        
        Returns:
            bool: True якщо файл існує
        """
        return self.filename.exists()
    
    def clear_file(self) -> bool:
        """
        Очищує файл (видаляє весь контент).
        
        Returns:
            bool: True якщо успішно
        """
        try:
            with open(self.filename, "w", encoding=self.encoding) as f:
                pass
            return True
        except Exception as e:
            self.logger.error(f"Error clearing file: {e}")
            return False
