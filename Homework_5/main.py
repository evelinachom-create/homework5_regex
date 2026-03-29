import re

def read_text() -> str:
    with open("texts02.txt", encoding="utf-8") as f:
        return f.read()

def main():
    text = read_text()

    expr_ua = r"\b[А-ҐЄІЇа-яґєії'ʼ]+\b"
    ua_words = re.findall(expr_ua, text)
    print("Кількість слів, введених літерами української мови: ", len(ua_words))

    expr_all = r"\b[a-zA-ZА-ЯҐЄІЇа-яґєії'ʼ]+\b"
    all_words = re.findall(expr_all, text)
    print("Кількість усіх слів: ", len(all_words))

    expr_num = r"\b\d+%\b|\b\d+\b|\b[IVXLCDM]+\b"
    num_results = re.findall(expr_num, text)
    print("Кількість числових значень: ", len(num_results))

if __name__ == "__main__":
    main()