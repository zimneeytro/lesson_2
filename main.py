import requests
from urllib.parse import quote


def translate_word(word: str, source: str = "en", target: str = "ru") -> str:
    """
    Переводит слово через Google Translate (неофициальный endpoint).

    :param word: слово для перевода
    :param source: исходный язык (en)
    :param target: целевой язык (ru)
    :return: переведённое слово
    """
    url = (
        "https://translate.googleapis.com/translate_a/single"
        f"?client=gtx&sl={source}&tl={target}&dt=t&q={quote(word)}"
    )

    headers = {
        "User-Agent": (
            "Mozilla/5.0 (Windows NT 10.0; Win64; x64) "
            "AppleWebKit/537.36 (KHTML, like Gecko) "
            "Chrome/120.0.0.0 Safari/537.36"
        )
    }

    response = requests.get(url, headers=headers, timeout=10)
    response.raise_for_status()

    # Ответ — вложенный список: [[["перевод", "оригинал", ...], ...], ...]
    data = response.json()
    translated = "".join(part[0] for part in data[0] if part[0])
    return translated


def main():
    word = input("Введите слово на английском: ").strip()
    if not word:
        print("Слово не введено.")
        return

    try:
        result = translate_word(word, source="en", target="ru")
        print(f"Перевод: {result}")
    except requests.RequestException as e:
        print(f"Ошибка сети: {e}")
    except (ValueError, KeyError, IndexError) as e:
        print(f"Ошибка разбора ответа: {e}")


if __name__ == "__main__":
    main()
