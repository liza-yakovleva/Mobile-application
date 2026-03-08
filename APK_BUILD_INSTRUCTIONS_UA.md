# 📱 APK BUILD INSTRUCTIONS - Survey Mobile Pro

## 🚀 Швидкий старт (3 способи)

---

## Метод 1️⃣: GitHub Actions (НАЙПРОСТІШИЙ) ⭐

Якщо ваш проект на GitHub:

### Кроки:
1. Запушьте код на GitHub
2. Перейдіть на вкладку **Actions**
3. Виберіть **"🤖 Build Android APK"**
4. Натисніть **"Run workflow"**
5. Чекайте 30-45 хвилин
6. Завантажьте APK з **Artifacts**

**Переваги:**
- ✅ Безкоштовно на GitHub
- ✅ Автоматично на кожен push
- ✅ Не потребує встановлення Java/Android SDK локально
- ✅ Хмарний сервер робить всю роботу

**Недоліки:**
- ⏱️ Займає 30-45 хвилин

---

## Метод 2️⃣: Локально на WSL2

### Якщо у вас Windows 10/11 з WSL2:

```bash
# 1. Відкрийте PowerShell
# 2. Запустіть Ubuntu
wsl

# 3. В Ubuntu терміналі:
mkdir -p ~/projects
cd ~/projects

# 4. Скопіюйте файли проекту в WSL
cp -r /mnt/l/LIZA/KNU/SEMESTER_8/РІК/lab4 survey-mobile
cd survey-mobile

# 5. Запустіть скрипт білда
sudo chmod +x build_apk.sh
./build_apk.sh
```

**Час:** 30-45 хвилин (перший раз довше)

---

## Метод 3️⃣: Docker (Ізольована середовище)

### Якщо у вас встановлений Docker:

```bash
# 1. Збудуйте Docker образ
docker build -f Dockerfile.apk -t survey-mobile-builder .

# 2. Запустіть білд
docker run -v $(pwd):/app survey-mobile-builder

# 3. APK буде в ./bin/
ls -lh bin/*.apk
```

---

## 📝 Для ВЧИТЕЛЯ: Демонстрація ПРЯМО ЗАРАЗ

Вам не потрібно чекати APK для показу. **Запустіть desktop версію:**

```bash
cd L:\LIZA\KNU\SEMESTER_8\РІК\lab4
python main.py
```

✅ Застосунок запуститься на вашому ПК за 2 секунди
- Показує повну функціональність
- Можна заповнити форму
- Результати зберігаються до файлу

---

## 🤖 GitHub Actions пошагово

### Якщо проект ще не на GitHub:

```bash
# 1. Ініціалізуйте Git
git init
git add .
git commit -m "Survey Mobile Pro - Professional Architecture"

# 2. Створіть репозиторій на github.com
# 3. Додайте remote
git remote add origin https://github.com/укучи/survey-mobile.git
git branch -M main
git push -u origin main
```

### Потім Actions автоматично запуститься:
1. Перейдіть на вкладку **Actions** в GitHub
2. Виберіть **"🤖 Build Android APK"**
3. Натисніть **"Run workflow"** → **"Run workflow"** (підтвердіть)

---

## 📱 Після отримання APK

### Встановлення на Android пристрій:

```bash
# 1. Підключіть пристрій з USB дебагом
adb devices

# 2. Встановіть APP
adb install bin/surveymobile-1.0.0-debug.apk

# 3. Запустіть
adb shell am start -n org.example.surveymobile/org.kivy.android.PythonActivity

# 4. Дізнайтеся результати
adb pull "/sdcard/surveymobile_results.txt" .
```

---

## ⚙️ Налаштування buildozer.spec

Файл `.spec` уже налаштований для:
- ✅ API рівень 34 (Android 14)
- ✅ Мінімум API 21 (Android 5.0)
- ✅ 64-bit архітектура (arm64-v8a)
- ✅ Дозволи: INTERNET, STORAGE
- ✅ KivyMD з Material Design

Якщо потрібно змінити, див. `buildozer.spec` на рядках:
- Назва: `title = Survey Mobile Pro`
- Пакет: `package.name = surveymobile`
- Версія: `version = 1.0.0`

---

## 🆘 Помилки й рішення

### "Unknown command/target android"
- ❌ Це помилка buildozer на Windows
- ✅ **Рішення:** Використовуйте GitHub Actions або WSL2/Linux

### "Java not found"
- ❌ На Windows без налаштування PATH
- ✅ **Рішення:** Використовуйте GitHub Actions

### "APK слишком большой" (> 150MB)
- ❌ Можна оптимізувати обрізкою залежностей  
- ✅ **Рішення:** Прочитайте `BUILD_APK_GUIDE.md`

---

## 📊 Статистика

| Показник | Значення |
|----------|----------|
| Розмір APK | 50-100 MB |
| Час білда | 30-45 хвилин (перший раз) |
| Время白皮 (наступні) | 5-10 хвилин |
| Мінім. API | Android 5.0 (API 21) |
| Цільовий API | Android 14 (API 34) |
| Архітектура | 64-bit (arm64-v8a) |

---

## 🎓 Висновок

**Найпростіший шлях для демонстрації вчителю:**

1. ✅ Desktop: `python main.py` (ЗАРАЗ)
2. ⏳ APK: GitHub Actions (30-45 хвилин)
3. 📱 Install: `adb install` на реальному пристрої

**Всі паралельно:** 
- Показуйте desktop демонстрацію вчителю
- Тим часом білдімо APK в облучі
- За 45 хвилин матимете готовий APK

---

## 📧 Потрібна допомога?

- 📖 Див. `BUILD_APK_GUIDE.md` для деталей
- 🐛 Звіти про помилки в Issues
- 💬 Обговорення в Discussions
