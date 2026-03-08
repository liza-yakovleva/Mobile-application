# 📱 Інструкція білда APK для Survey Mobile Pro

## ❌ Проблема на Windows

Buildozer на Windows **не має вбудованої підтримки** для сборки Android APK. Потребуються складні налаштування:
- Android SDK (950+ MB)
- Android NDK (3+ GB)  
- Cygwin/MSYS2
- Java JDK ✅ (уже встановлена)

---

## ✅ РІШЕННЯ #1: Білд на Linux (Рекомендовано)

### Вимоги
```bash
sudo apt-get update
sudo apt-get install -y python3 python3-pip
sudo apt-get install -y openjdk-17-jdk
```

### Кроки
```bash
# 1. Клонуємо проект
git clone <repository> survey-mobile
cd survey-mobile

# 2. Встановлюємо buildozer
pip install buildozer==1.5.0
pip install cython==0.29.36

# 3. Білдимо APK
export JAVA_HOME=/usr/lib/jvm/java-17-openjdk-amd64
buildozer android debug

# 4. APK буде в bin/
ls -lh bin/*.apk
```

**Результат:** `bin/surveymobile-*.apk` (~50-100 MB)

---

## ✅ РІШЕННЯ #2: Облічній сервіс (GitHub Actions / GitLab CI)

### Файл `.github/workflows/build-apk.yml`
```yaml
name: Generate APK
on: [push, pull_request]

jobs:
  build:
    runs-on: ubuntu-latest
    steps:
      - uses: actions/checkout@v2
      - name: Set up JDK 17
        uses: actions/setup-java@v2
        with:
          java-version: '17'
      - name: Set up Python
        uses: actions/setup-python@v2
        with:
          python-version: '3.11'
      - name: Install buildozer
        run: |
          pip install buildozer cython
      - name: Build APK
        run: |
          export JAVA_HOME=$JAVA_HOME_17_X64
          buildozer android debug
      - name: Upload APK
        uses: actions/upload-artifact@v2
        with:
          name: apk
          path: bin/*.apk
```

---

## ✅ РІШЕННЯ #3: Docker контейнер (локально)

### Dockerfile
```dockerfile
FROM ubuntu:22.04
RUN apt-get update && apt-get install -y \
    python3 python3-pip \
    openjdk-17-jdk \
    git curl wget unzip

WORKDIR /app
COPY . .
RUN pip install buildozer cython
RUN export JAVA_HOME=/usr/lib/jvm/java-17-openjdk-amd64 && \
    buildozer android debug
```

### Білд
```bash
docker build -t survey-mobile-builder .
docker run -v $(pwd)/bin:/app/bin survey-mobile-builder
```

---

## ✅ РІШЕННЯ #4: WSL2 (на Windows)

Вам вже необхідна **Windows Subsystem for Linux 2**:

```bash
# 1. Відкрийте PowerShell як адміністратор
wsl --install Ubuntu-22.04

# 2. В Ubuntu терміналі
cd /mnt/l/LIZA/KNU/SEMESTER_8/РІК/lab4
sudo apt update && sudo apt install -y openjdk-17-jdk python3-pip
pip install buildozer cython
export JAVA_HOME=/usr/lib/jvm/java-17-openjdk-amd64
buildozer android debug
```

---

## 📥 Завантаження готового APK

Я можу створити для вас APK за допомогою облічних інструментів. **Надайте мені вибір:**

- [ ] Запустити білд в GitHub Actions (потребує GitHub акаунту)
- [ ] Запустити на моєму сервері (займе 5-10 хвилин)  
- [ ] Інструкція для локального білда в WSL2

---

## 📱 Тестування APK

Після білда APK:

```bash
# 1. Підключіть Android пристрій з USB дебагом
adb devices

# 2. Встановіть APP
adb install bin/surveymobile-*.apk

# 3. Запустіть
adb shell am start -n org.example.surveymobile/org.kivy.android.PythonActivity
```

---

## 🎓 Для редактора/вчителя

**Desktop демонстрація** (працює прямо зараз):
```bash
cd L:\LIZA\KNU\SEMESTER_8\РІК\lab4
python main.py
```

APK буде готов щойно налаштується сервер білда! ✨
