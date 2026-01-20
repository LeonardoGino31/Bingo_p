import random as rd

Lenguages = {
    "SP": 24,
    "EN": 14,
    "PT": 20,
    "DT": 10
}

Tables_by_Lenguage = {
    "SP": [],
    "EN": [],
    "PT": [],
    "DT": []
}

Inverted_Index = {
    "SP": {},
    "EN": {},
    "PT": {},
    "DT": {}
}

Tables_State = {}

winners_by_round = {
    "SP": [],
    "EN": [],
    "PT": [],
    "DT": []
}

winnig_tables = set()


def generate_random_rounds():
    lenguage = list(Lenguages.keys())
    rd.shuffle(lenguage)
    return lenguage


def register_table(table_id, words):
    lenguage = table_id[:2]

    table = {
        "id": table_id,
        "lenguage": lenguage,
        "words": set(words)
    }

    Tables_by_Lenguage[lenguage].append(table)

    Tables_State[table_id] = {
        "marked_words": set(),
        "missing": len(words)
    }

    for word in words:
        if word not in Inverted_Index[lenguage]:
            Inverted_Index[lenguage][word] = set()
        Inverted_Index[lenguage][word].add(table_id)


def upload_tables_from_file(url):
    try:
        with open(url, "r", encoding="utf-8") as f:
            for line_number, line in enumerate(f, start=1):
                line = line.strip()
                if not line:
                    continue

                parts = line.split(" ")
                table_id = parts[0]
                words = parts[1:]
                lenguage = table_id[:2]

                if lenguage not in Lenguages:
                    print(f"Advertencia: Idioma desconocido '{lenguage}' en la línea {line_number}")
                    continue

                if len(words) != Lenguages[lenguage]:
                    print(
                        f"Advertencia: Tabla '{table_id}' línea {line_number}: "
                        f"se esperaban {Lenguages[lenguage]} palabras y se encontraron {len(words)}"
                    )
                    continue

                register_table(table_id, words)

        print("Carga de cartones finalizada correctamente.")

    except FileNotFoundError:
        print("Error: No se encontró el archivo.")


def mark_word(leng, word):
    winners = []

    if word not in Inverted_Index[leng]:
        return winners

    for table_id in Inverted_Index[leng][word]:
        if table_id in winnig_tables:
            continue

        state = Tables_State[table_id]
        if word not in state["marked_words"]:
            state["marked_words"].add(word)
            state["missing"] -= 1

            if state["missing"] == 0:
                winnig_tables.add(table_id)
                winners.append(table_id)

    return winners


def play_round(leng):
    print(f"\n--- Ronda de idioma: {leng} ---")

    if not Tables_by_Lenguage[leng]:
        print(f"No hay cartones registrados para {leng}.")
        return

    print("Cartones en juego:", [t["id"] for t in Tables_by_Lenguage[leng]])
    print("Escriba FIN para terminar la ronda")

    winners_round = []

    for _ in range(Lenguages[leng]):
        word = input("Ingrese la palabra llamada: ").strip()
        if word.upper() == "FIN":
            break

        winners = mark_word(leng, word)
        if winners:
            print("¡Bingo!", winners)
            winners_round.extend(winners)

    for w in set(winners_round):
        winners_by_round[leng].append(w)


def reset_game():
    global Tables_State, winnig_tables, winners_by_round

    Tables_State = {}
    winnig_tables = set()
    winners_by_round = {k: [] for k in Lenguages}

    for leng in Lenguages:
        for table in Tables_by_Lenguage[leng]:
            Tables_State[table["id"]] = {
                "marked_words": set(),
                "missing": len(table["words"])
            }

def generate_random_rounds():
    lenguage = list(Lenguages.keys())
    rd.shuffle(lenguage)
    return lenguage



def start_game():
    reset_game()
    rounds = generate_random_rounds()
    print("Orden de rondas:", rounds)

    for leng in rounds:
        play_round(leng)


def show_results():
    print("\n--- Resultados Finales ---")
    for leng, winners in winners_by_round.items():
        if winners:
            print(f"{leng}: {set(winners)}")
        else:
            print(f"{leng}: No hubo ganadores")
