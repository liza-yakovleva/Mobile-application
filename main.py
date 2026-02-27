"""
Лабораторна робота №4: Mobile Application Development
Тема: Розробка кросплатформеного мобільного застосунку "Форма опитування"
Технологічний стек: Python 3.12, KivyMD (Material Design framework)

Архітектурні особливості:
1. Використано декларативну мову розмітки KV для відокремлення логіки від UI.
2. Реалізовано адаптивну верстку за допомогою ScrollView для підтримки різних екранів.
3. Впроваджено валідацію вхідних даних через модальні діалогові вікна (MDDialog).
4. Забезпечено персистентність даних шляхом потокового запису у файлову систему.
"""

import datetime
import os
from kivy.lang import Builder
from kivy.config import Config

# Попередня конфігурація вікна для симуляції мобільного пристрою на десктопі
Config.set('graphics', 'resizable', True)
Config.set('graphics', 'width', '400')
Config.set('graphics', 'height', '750')

from kivymd.app import MDApp
from kivymd.uix.screen import MDScreen
from kivymd.uix.button import MDRaisedButton, MDFlatButton
from kivymd.uix.dialog import MDDialog

# KV-розмітка: Опис графічного інтерфейсу згідно з принципами Material Design
KV = '''
MDScreen:
    md_bg_color: [0.98, 0.98, 0.99, 1]

    MDBoxLayout:
        orientation: 'vertical'
        padding: ["15dp", "15dp", "15dp", "15dp"]

        MDLabel:
            text: "Анкета користувача (Mobile)"
            halign: "center"
            font_style: "H5"
            theme_text_color: "Primary"
            bold: True
            size_hint_y: None
            height: "60dp"

        ScrollView:
            do_scroll_x: False
            MDBoxLayout:
                orientation: 'vertical'
                size_hint_y: None
                height: self.minimum_height
                spacing: "15dp"
                padding: [0, "10dp", 0, "40dp"]

                # Блок 1: Ідентифікація користувача (Текстовий ввід)
                MDTextField:
                    id: user_name
                    hint_text: "1. Прізвище та ім'я"
                    mode: "rectangle"
                    fill_color_normal: [1, 1, 1, 1]

                MDTextField:
                    id: user_age
                    hint_text: "2. Ваш вік"
                    mode: "rectangle"
                    input_filter: 'int'
                    fill_color_normal: [1, 1, 1, 1]

                # Блок 2: Оцінка складності (Радіокнопки / Ексклюзивний вибір)
                MDBoxLayout:
                    orientation: 'vertical'
                    adaptive_height: True
                    spacing: "5dp"
                    
                    MDLabel:
                        text: "3. Оцініть складність проекту (1-5):"
                        font_style: "Subtitle1"
                        theme_text_color: "Secondary"
                        bold: True

                    MDBoxLayout:
                        orientation: 'horizontal'
                        adaptive_height: True
                        spacing: "2dp"
                        MDCheckbox:
                            group: 'rating'
                            id: r1
                            size_hint: [None, None]
                            size: ["42dp", "42dp"]
                        MDLabel: 
                            text: "1"
                        MDCheckbox:
                            group: 'rating'
                            id: r2
                            size_hint: [None, None]
                            size: ["42dp", "42dp"]
                        MDLabel: 
                            text: "2"
                        MDCheckbox:
                            group: 'rating'
                            id: r3
                            active: True
                            size_hint: [None, None]
                            size: ["42dp", "42dp"]
                        MDLabel: 
                            text: "3"
                        MDCheckbox:
                            group: 'rating'
                            id: r4
                            size_hint: [None, None]
                            size: ["42dp", "42dp"]
                        MDLabel: 
                            text: "4"
                        MDCheckbox:
                            group: 'rating'
                            id: r5
                            size_hint: [None, None]
                            size: ["42dp", "42dp"]
                        MDLabel: 
                            text: "5"

                # Блок 3: Стек технологій (Чекбокси / Множинний вибір)
                MDBoxLayout:
                    orientation: 'vertical'
                    adaptive_height: True
                    spacing: "10dp"

                    MDLabel:
                        text: "4. Які технології ви вивчаєте?"
                        font_style: "Subtitle1"
                        theme_text_color: "Secondary"
                        bold: True

                    MDBoxLayout:
                        adaptive_height: True
                        spacing: "10dp"
                        MDCheckbox:
                            id: chk_py
                            size_hint: [None, None]
                            size: ["40dp", "40dp"]
                        MDLabel: 
                            text: "Python / KivyMD"
                        
                    MDBoxLayout:
                        adaptive_height: True
                        spacing: "10dp"
                        MDCheckbox:
                            id: chk_sql
                            size_hint: [None, None]
                            size: ["40dp", "40dp"]
                        MDLabel: 
                            text: "Databases (SQL)"

                    MDBoxLayout:
                        adaptive_height: True
                        spacing: "10dp"
                        MDCheckbox:
                            id: chk_git
                            size_hint: [None, None]
                            size: ["40dp", "40dp"]
                        MDLabel: 
                            text: "Git / Docker"

                    MDBoxLayout:
                        adaptive_height: True
                        spacing: "10dp"
                        MDCheckbox:
                            id: chk_ml
                            size_hint: [None, None]
                            size: ["40dp", "40dp"]
                        MDLabel: 
                            text: "Machine Learning (LSTM/RF)"

                # Блок 4: Розширений відгук (Множинна стрічка вводу)
                MDTextField:
                    id: comments
                    hint_text: "5. Ваші пропозиції"
                    mode: "rectangle"
                    multiline: True
                    fill_color_normal: [1, 1, 1, 1]

                # Декоративний відступ для покращення UX (User Experience)
                Widget:
                    size_hint_y: None
                    height: "15dp"

                # Кнопка фіналізації: Компактне розміщення без тіні (Flat design style)
                MDRaisedButton:
                    text: "ЗБЕРЕГТИ РЕЗУЛЬТАТИ"
                    size_hint_x: 1
                    height: "55dp"
                    md_bg_color: [0.15, 0.68, 0.37, 1]
                    elevation: 0  
                    on_release: app.process_and_save()
'''

class SurveyMobileApp(MDApp):
    """
    Головний контролер застосунку. Керує життєвим циклом програми 
    та обробкою сигналів від інтерфейсу користувача.
    """
    dialog = None

    def build(self):
        """Ініціалізація кольорової схеми та завантаження KV-компонентів."""
        self.theme_cls.primary_palette = "Green"
        self.theme_cls.theme_style = "Light"
        return Builder.load_string(KV)

    def show_alert(self, title, text):
        """Метод для виклику системних модальних діалогів (Валідація/Успіх)."""
        if not self.dialog:
            self.dialog = MDDialog(
                title=title,
                text=text,
                buttons=[
                    MDFlatButton(
                        text="OK",
                        theme_text_color="Custom",
                        text_color=self.theme_cls.primary_color,
                        on_release=lambda x: self.dialog.dismiss()
                    ),
                ],
            )
        else:
            self.dialog.title = title
            self.dialog.text = text
        self.dialog.open()

    def process_and_save(self):
        """Збір даних з віджетів, валідація та запис у текстовий файл."""
        user_name = self.root.ids.user_name.text.strip()
        user_age = self.root.ids.user_age.text.strip()
        
        # Перевірка на заповнення обов'язкових полів
        if not user_name or not user_age:
            self.show_alert("Помилка", "Будь ласка, заповніть Ім'я та Вік!")
            return

        # Агрегація даних з чекбоксів (множинний вибір)
        techs = []
        if self.root.ids.chk_py.active: techs.append("Python")
        if self.root.ids.chk_sql.active: techs.append("SQL")
        if self.root.ids.chk_git.active: techs.append("Git/Docker")
        if self.root.ids.chk_ml.active: techs.append("ML")
        
        # Визначення обраної оцінки (радіокнопки)
        rating = "3"
        for r_id in ['r1', 'r2', 'r3', 'r4', 'r5']:
            if self.root.ids[r_id].active:
                rating = r_id[1]

        # Формування структурного звіту з часовою міткою
        timestamp = datetime.datetime.now().strftime("%Y-%m-%d %H:%M:%S")
        report = (f"--- Mobile Report {timestamp} ---\n"
                  f"Користувач: {user_name}, Вік: {user_age}\n"
                  f"Оцінка: {rating}\n"
                  f"Технології: {', '.join(techs) if techs else 'Не вказано'}\n"
                  f"Коментар: {self.root.ids.comments.text}\n"
                  f"{'='*30}\n")

        try:
            # Збереження даних у локальний файл згідно з варіантом завдання
            with open("mobile_results.txt", "a", encoding="utf-8") as f:
                f.write(report)
            self.show_alert("Успіх", "Дані збережено у файл mobile_results.txt!")
            self.clear_fields()
        except Exception as e:
            self.show_alert("Помилка", str(e))

    def clear_fields(self):
        """Метод для очищення всіх полів форми після успішного збереження."""
        self.root.ids.user_name.text = ""
        self.root.ids.user_age.text = ""
        self.root.ids.comments.text = ""
        for chk in [self.root.ids.chk_py, self.root.ids.chk_sql, 
                    self.root.ids.chk_git, self.root.ids.chk_ml]:
            chk.active = False

if __name__ == "__main__":
    # Запуск життєвого циклу застосунку
    SurveyMobileApp().run()
    