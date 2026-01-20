from bingo_core import upload_tables_from_file, start_game, mark_word, Lenguages, generate_random_rounds
from word_bank import load_word_bank_from_excel, reset_used_words, get_random_word, mark_word_as_used


wordBank = "data/word_bank_30.xlsx"

def play_round_word_bank(leng):
    print(f"\n--- Ronda {leng} (Modalidad Banco de Palabras) ---")

    for _ in range(Lenguages[leng]):
        while True:
            word = get_random_word(leng)
            if word is None:
                print("No quedan palabras disponibles.")
                return

            print(f"Palabra propuesta: '{word}'")
            choice = input("¿Desea jugar esta palabra? (s/n): ").strip().lower()

            if choice == "s":
                mark_word_as_used(leng, word)
                winners = mark_word(leng, word)

                if winners:
                    print("¡BINGO!", winners)
                break

def play_round_word_bank_batch(leng):
    print(f"\n--- Ronda {leng} (Banco de Palabras - Lote) ---")

    default_amount = Lenguages[leng]
    print(f"Cantidad estándar de palabras para {leng}: {default_amount}")

    choice = input("¿Desea usar esta cantidad? (s/n): ").strip().lower()

    if choice == "s":
        amount = default_amount
    else:
        while True:
            try:
                amount = int(input("Ingrese la cantidad de palabras a usar: "))
                if amount > 0:
                    break
            except ValueError:
                pass
            print("Cantidad inválida.")

    selected_words = []

    for _ in range(amount):
        word = get_random_word(leng)
        if word is None:
            print("No quedan suficientes palabras en el banco.")
            break
        mark_word_as_used(leng, word)
        selected_words.append(word)

    print("Palabras seleccionadas:", selected_words)
    message = "No hubo ganadores en esta ronda."
    for word in selected_words:
        winners = mark_word(leng, word)
        if winners:
            message = f"¡BINGO! Cartones ganadores: {winners}"
    print(message)


def menu():
    while True:
        print("\n--- Bingo_P ---")
        print("1. Cargar cartones desde archivo")
        print("2. Cargar banco de palabras (Excel)")
        print("3. Iniciar partida (manual)")
        print("4. Iniciar partida (modalidad banco)")
        print("5. Iniciar partida (modalidad banco - lotes)")
        print("6. Salir")

        choice = input("Seleccione una opción: ").strip()

        if choice == "1":
            ruta = input("Ruta cartones: ").strip()
            upload_tables_from_file(ruta)

        elif choice == "2":
            load_word_bank_from_excel(wordBank)

        elif choice == "3":
            start_game()

        elif choice == "4":
            reset_used_words()
            rounds = generate_random_rounds()
            print("Orden aleatorio de rondas:", rounds)
            for lang in rounds:
                play_round_word_bank(lang)
        elif choice == "5":
            reset_used_words()
            rounds = generate_random_rounds()
            print("Orden aleatorio de rondas:", rounds)

            for lang in rounds:
                play_round_word_bank_batch(lang)

        elif choice == "6":
            break

if __name__ == "__main__":
    menu()
