"""
Survey Mobile Pro: Мобільна аплікація для опитування користувачів
Точка входу у програму
"""

from src.app import create_app


def main():
    """Точка входу: запуск аплікації."""
    app = create_app()
    app.run()


if __name__ == "__main__":
    main()
    