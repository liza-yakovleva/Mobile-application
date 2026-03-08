"""
Головний контроллер застосунку Survey Mobile Pro.
Керує життєвим циклом програми та обробкою сигналів від інтерфейсу.
"""

import logging
from typing import Optional

from kivy.config import Config

from kivymd.app import MDApp

from src.screens.survey_screen import load_survey_screen
from src.models.survey_model import SurveyData
from src.utils.validators import validate_survey_data
from src.utils.file_handler import FileHandler
from src.ui.dialogs import create_alert_dialog

import config.settings as settings


# Налаштування логування
logging.basicConfig(
    level=logging.INFO,
    format='%(asctime)s - %(name)s - %(levelname)s - %(message)s'
)
logger = logging.getLogger(__name__)


# Попередня конфігурація вікна до ініціалізації KivyMD
Config.set('graphics', 'resizable', str(settings.WINDOW_RESIZABLE).lower())
Config.set('graphics', 'width', str(settings.WINDOW_WIDTH))
Config.set('graphics', 'height', str(settings.WINDOW_HEIGHT))


class SurveyMobileApp(MDApp):
    """
    Головна класс мобільної аплікації для опитування.
    Керує UI компонентами та логікою обробки даних.
    """
    
    def __init__(self, **kwargs):
        super().__init__(**kwargs)
        self.logger = logging.getLogger(__name__)
        self.survey_data = SurveyData()
        self.file_handler = FileHandler(settings.OUTPUT_FILE, settings.OUTPUT_ENCODING)
        self.dialog: Optional[object] = None
        self.title = "Survey Mobile Pro"

    def build(self):
        """Ініціалізація кольорової схеми та завантаження UI."""
        self.logger.info("Building application...")
        
        # Налаштування теми Material Design
        self.theme_cls.primary_palette = settings.PRIMARY_COLOR
        self.theme_cls.theme_style = settings.THEME_STYLE
        
        # Завантаження UI екрану
        screen = load_survey_screen()
        self.logger.info("UI screen loaded successfully")
        
        return screen

    def on_start(self):
        """Вибивається при запуску аплікації."""
        self.logger.info("Application started")
        return super().on_start()

    def on_stop(self):
        """Вибивається при закритті аплікації."""
        self.logger.info("Application stopped")
        return super().on_stop()

    def show_alert(self, title: str, text: str, on_dismiss=None):
        """
        Показує модальне вікно сповіщення.
        
        Args:
            title (str): Заголовок діалогу
            text (str): Текст повідомлення
            on_dismiss: Функція при закритті
        """
        self.dialog = create_alert_dialog(self, title, text, on_dismiss)
        self.dialog.open()
        self.logger.info(f"Alert shown: {title}")

    def _collect_form_data(self):
        """
        Збирає дані з форми в модель.
        
        Returns:
            SurveyData: Заповнена модель даних
        """
        root = self.root
        
        # Текстові поля
        survey_data = SurveyData(
            user_name=root.ids.user_name.text.strip(),
            user_age=root.ids.user_age.text.strip(),
            comments=root.ids.comments.text.strip()
        )
        
        # Оцінка (радіокнопки)
        for r_id in ['r1', 'r2', 'r3', 'r4', 'r5']:
            if root.ids[r_id].active:
                survey_data.rating = r_id[1]
                break
        
        # Технології (Чекбокси)
        tech_map = {
            'chk_py': 'Python',
            'chk_sql': 'SQL',
            'chk_git': 'Git/Docker',
            'chk_ml': 'Machine Learning'
        }
        
        for checkbox_id, tech_name in tech_map.items():
            if root.ids[checkbox_id].active:
                survey_data.technologies.append(tech_name)
        
        return survey_data

    def process_and_save(self):
        """Збір даних, валідація та запис у файл."""
        self.logger.info("Processing form data...")
        
        # Збір даних
        survey_data = self._collect_form_data()
        
        # Валідація
        is_valid, error_msg = validate_survey_data(
            survey_data.user_name,
            survey_data.user_age
        )
        
        if not is_valid:
            self.logger.warning(f"Validation failed: {error_msg}")
            self.show_alert("Помилка валідації", error_msg)
            return
        
        # Запис у файл
        report = survey_data.to_string()
        if self.file_handler.append_data(report):
            self.logger.info("Data saved successfully")
            self.show_alert(
                "Успіх",
                f"Дані збережено у файл {settings.OUTPUT_FILE}!",
                on_dismiss=self.clear_fields
            )
        else:
            self.logger.error("Failed to save data")
            self.show_alert(
                "Помилка",
                f"Не вдалося записати у файл {settings.OUTPUT_FILE}"
            )

    def clear_fields(self):
        """Очищує всі поля форми."""
        root = self.root
        root.ids.user_name.text = ""
        root.ids.user_age.text = ""
        root.ids.comments.text = ""
        
        # Очистити чекбокси технологій
        for checkbox_id in ['chk_py', 'chk_sql', 'chk_git', 'chk_ml']:
            root.ids[checkbox_id].active = False
        
        # Скинути рейтинг на 3
        root.ids.r3.active = True
        for r_id in ['r1', 'r2', 'r4', 'r5']:
            root.ids[r_id].active = False
        
        self.logger.info("Form fields cleared")


def create_app() -> SurveyMobileApp:
    """
    Фабрична функція для創建 екземпляру аплікації.
    
    Returns:
        SurveyMobileApp: Ініціалізована аплікація
    """
    return SurveyMobileApp()
