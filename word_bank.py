from openpyxl import load_workbook
import random

Word_Bank = {
    "SP": set(),
    "EN": set(),
    "PT": set(),
    "DT": set()
}
Used_Words = {
    "SP": set(),
    "EN": set(),
    "PT": set(),
    "DT": set()
}

def get_random_word(lang):
    available = list(Word_Bank[lang] - Used_Words[lang])
    if not available:
        return None
    return random.choice(list(available))


def mark_word_as_used(lang, word):
    Used_Words[lang].add(word)


def reset_used_words():
    for lang in Used_Words:
        Used_Words[lang].clear()

def load_word_bank_from_excel(path):
    try:
        wb = load_workbook(path)
        ws = wb.active

        for row in ws.iter_rows(min_row=2, values_only=True):
            sp, en, pt, dt = row

            if sp:
                Word_Bank["SP"].add(sp.strip())
            if en:
                Word_Bank["EN"].add(en.strip())
            if pt:
                Word_Bank["PT"].add(pt.strip())
            if dt:
                Word_Bank["DT"].add(dt.strip())

        print("Banco de palabras cargado correctamente:")
        for lang in Word_Bank:
            print(f"{lang}: {len(Word_Bank[lang])} palabras")

    except Exception as e:
        print(f"Error al cargar banco de palabras: {e}")


