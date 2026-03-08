# Внесок у розвиток Survey Mobile Pro

Дякую за зацікавленість у розвитку проєкту! Цей документ описує як правильно робити внески.

## 🚀 Початок роботи

1. **Склонуйте репозиторій**
```bash
git clone <repository-url>
cd lab4
```

2. **Створіть вертуальне середовище**
```bash
python -m venv venv
.\venv\Scripts\activate  # Windows
source venv/bin/activate  # Linux/Mac
```

3. **Встановіть залежності для розроботки**
```bash
pip install -r requirements.txt
pip install -e .  # Встановити пакет у режимі розробки
```

## 📝 Стиль коду

Дотримуйтесь цих стилист:

### 1. **PEP 8 - Python стилі гід**
```bash
# Перевірка
flake8 src/

# Автоматичне форматування
black src/ --line-length 100
```

### 2. **Type Hints (Типізація)**
```python
# ✅ ДОБРЕ
def validate_age(age: str) -> Tuple[bool, str]:
    ...

# ❌ ПОГАНО
def validate_age(age):
    ...
```

### 3. **Docstrings (Документація)**
```python
# ✅ ДОБРЕ
def create_alert_dialog(
    app,
    title: str,
    text: str
) -> MDDialog:
    """
    Створює модальне вікно сповіщення.
    
    Args:
        app: Посилання на MDApp для доступу до теми
        title (str): Заголовок діалогу
        text (str): Текст повідомлення
        
    Returns:
        MDDialog: Налаштований діалог
    """
    ...
```

### 4. **Назви змінних**
```python
# ✅ ГАРНІ НАЗВИ
user_name = "Сергій Іванович"
is_valid = True
file_handler = FileHandler("results.txt")

# ❌ ПОГАНІ НАЗВИ
u = "Сергій"
v = True
fh = FileHandler()
```

## 🌳 Git workflow

1. **Створіть гілку для функції**
```bash
git checkout -b feature/your-feature-name
# або для виправлення помилок
git checkout -b bugfix/issue-name
```

2. **Комітьте часто з чіткими повідомленнями**
```bash
# ✅ ДОБРЕ
git commit -m "feat: Add user input validation for age field"
git commit -m "fix: Handle UTF-8 encoding in file writing"

# ❌ ПОГАНО
git commit -m "update"
git commit -m "fixes stuff"
```

3. **Інструкції для Push**
```bash
git push origin feature/your-feature-name
```

4. **Crear Pull Request (PR)**
   - Опишіть що змінилось
   - Посилайтеся на issue якщо є
   - Дайте прикінці скріншотів если це UI зміна

## 🧪 Тестування перед комітом

```bash
# Запустіть тести
python -m pytest tests_validators.py -v

# Перевірьте стиль
flake8 src/

# Переконайтеся, що аплікація запускається
python main.py
```

## 📋 Типи внесків

### 🐛 Виправлення помилок (Bug Fix)
1. Опишіть помилку в title
2. Надайте кроки для відтворення
3. Пропозиція виправлення в PR

### ✨ Нова функціональність (Feature)
1. Обговоріть ідею в issue
2. Дотримуйтесь архітектури (див. [ARCHITECTURE.md](ARCHITECTURE.md))
3. Додайте тести для нової функціональності
4. Оновіть README.md якщо потрібно

### 📚 Покращення документації
1. Виправляйте помилки в англійській/українській
2. Додавайте приклади коду
3. Пояснюйте складні концепції

### ♻️ Рефакторинг коду
1. Не міняйте функціональність
2. Покращуйте читабельність та тести
3. Описуйте причину рефакторинга в PR

## 🎯 Вимоги для PR

✅ **Мусить бути:**
- [ ] Код слідує PEP 8 та project стилюю
- [ ] Додані/оновлені тести
- [ ] Документація оновлена
- [ ] Commits мають чіткі повідомлення
- [ ] Гілка синхронізована з main

❌ **Мусить НЕ бути:**
- Merge конфліктів
- Закоментованого коду
- Подвійного функціоналу
- Порушень дизайну архітектури

## 📦 Процес Review

1. Автор PR запитує review у мейнтейнерів
2. Мейнтейнер переглядає код та тести
3. Якщо все добре → merge
4. Якщо є зауваження → автор робить правки та push

## 🏆 Кодекс поведінки

- Будьте вважливі та конструктивні
- Цінуйте різні точки зору
- Поважайте приватність інших
- Сповіщайте про неадекватну поведінку

## 📧 Контакти

Питання або пропозиції?
- 📌 Відкрийте Issue на GitHub
- 💬 Обговоріть в Discussions
- 📨 Напишіть розробнику

---

**Спасибі за внесок у Survey Mobile Pro! 🙏**

*Contributing Guidelines v1.0 | 2024*
