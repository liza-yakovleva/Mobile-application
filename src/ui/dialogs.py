"""
Модуль для створення модальних діалогів та сповіщень.
Містить фабричні функції для стандартизованих діалогів.
"""

from kivymd.uix.dialog import MDDialog
from kivymd.uix.button import MDFlatButton
from typing import Callable, Optional


def create_alert_dialog(
    app,
    title: str,
    text: str,
    on_dismiss: Optional[Callable] = None
) -> MDDialog:
    """
    Створює модальне вікно сповіщення.
    
    Args:
        app: Посилання на MDApp для доступу до теми
        title (str): Заголовок діалогу
        text (str): Текст повідомлення
        on_dismiss (Optional[Callable]): Callback при закритті діалогу
        
    Returns:
        MDDialog: Налаштований діалог
    """
    def _on_dismiss(dialog):
        if on_dismiss:
            on_dismiss()
        dialog.dismiss()
    
    dialog = MDDialog(
        title=title,
        text=text,
        buttons=[
            MDFlatButton(
                text="OK",
                theme_text_color="Custom",
                text_color=app.theme_cls.primary_color,
                on_release=_on_dismiss,
            ),
        ],
    )
    
    return dialog


def create_confirmation_dialog(
    app,
    title: str,
    text: str,
    on_confirm: Callable,
    on_cancel: Optional[Callable] = None
) -> MDDialog:
    """
    Створює діалог з кнопками підтвердження/скасування.
    
    Args:
        app: Посилання на MDApp
        title (str): Заголовок
        text (str): Текст повідомлення
        on_confirm (Callable): Функція при "Так"
        on_cancel (Optional[Callable]): Функція при "Ні"
        
    Returns:
        MDDialog: Діалог з двома кнопками
    """
    dialog = MDDialog(
        title=title,
        text=text,
        buttons=[
            MDFlatButton(
                text="Скасувати",
                theme_text_color="Custom",
                text_color=app.theme_cls.primary_color,
                on_release=lambda x: (on_cancel() if on_cancel else None, dialog.dismiss()),
            ),
            MDFlatButton(
                text="Підтвердити",
                theme_text_color="Custom",
                text_color=app.theme_cls.primary_color,
                on_release=lambda x: (on_confirm(), dialog.dismiss()),
            ),
        ],
    )
    
    return dialog
