"""
Екран опитування користувача.
Містить весь UI для збору даних форми.
"""

from kivy.lang import Builder

# KV-розмітка для екрану опитування
KV_SURVEY_SCREEN = '''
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

                # Декоративний відступ
                Widget:
                    size_hint_y: None
                    height: "15dp"

                # Кнопка фіналізації
                MDRaisedButton:
                    text: "ЗБЕРЕГТИ РЕЗУЛЬТАТИ"
                    size_hint_x: 1
                    height: "55dp"
                    md_bg_color: [0.15, 0.68, 0.37, 1]
                    elevation: 0  
                    on_release: app.process_and_save()
'''


def load_survey_screen():
    """Завантажує KV розмітку для екрану опитування."""
    return Builder.load_string(KV_SURVEY_SCREEN)
