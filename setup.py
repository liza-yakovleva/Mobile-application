"""
Setup конфігурація для Survey Mobile Pro пакета
Дозволяє встановлювати застосунок як пакет Python
"""

from setuptools import setup, find_packages

with open("README.md", "r", encoding="utf-8") as fh:
    long_description = fh.read()

setup(
    name="survey-mobile-pro",
    version="1.0.0",
    author="Єлизавета Дмитрівна Яковлева",
    author_email="student@example.com",
    description="Мобільна аплікація для опитування користувачів на базі KivyMD",
    long_description=long_description,
    long_description_content_type="text/markdown",
    url="https://github.com/yourusername/survey-mobile-pro",
    packages=find_packages(),
    classifiers=[
        "Programming Language :: Python :: 3",
        "Programming Language :: Python :: 3.10",
        "Programming Language :: Python :: 3.11",
        "Programming Language :: Python :: 3.12",
        "License :: OSI Approved :: MIT License",
        "Operating System :: OS Independent",
        "Development Status :: 4 - Beta",
        "Intended Audience :: Developers",
        "Topic :: Software Development :: Libraries :: Python Modules",
    ],
    python_requires=">=3.10",
    install_requires=[
        "kivy>=2.3.0",
        "kivymd>=1.1.1",
        "python-dateutil>=2.8.2",
    ],
    extras_require={
        "dev": [
            "pytest>=7.4.0",
            "pytest-cov>=4.1.0",
            "black>=23.7.0",
            "flake8>=6.0.0",
            "buildozer>=1.5.0",
        ],
    },
    entry_points={
        "console_scripts": [
            "survey-mobile-pro=src.app:main",
        ],
    },
)
