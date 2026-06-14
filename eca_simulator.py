import numpy as np
import matplotlib.pyplot as plt
import matplotlib.animation as animation
import sys


def generate_rule_binary(rule_number):
    """Konwertuje numer reguły (0-255) na tablicę 8 bitów."""
    return np.array([int(x) for x in np.binary_repr(rule_number, 8)], dtype=np.uint8)


def apply_rule(current_row, rule_binary):
    """
    Oblicza nową generację korzystając z periodycznych warunków brzegowych.
    """
    left = np.roll(current_row, 1)
    right = np.roll(current_row, -1)

    neighborhood = 4 * left + 2 * current_row + 1 * right
    return rule_binary[7 - neighborhood]


def simulate_eca(rule_number, width, steps, random_start):
    """Główna pętla symulatora ECA."""
    rule_binary = generate_rule_binary(rule_number)
    grid = np.zeros((steps, width), dtype=np.uint8)

    if random_start:
        grid[0] = np.random.choice([0, 1], size=width)
    else:
        grid[0, width // 2] = 1

    for t in range(steps - 1):
        grid[t + 1] = apply_rule(grid[t], rule_binary)

    return grid


def main_menu():
    """Interaktywne menu w terminalu do pobierania parametrów od użytkownika."""
    print("SYMULATOR ELEMENTARNYCH AUTOMATÓW KOMÓRKOWYCH")

    try:
        rule_number = int(input("Podaj numer reguły (0-255) [domyślnie 30]: ") or 30)
        if not (0 <= rule_number <= 255):
            print("Błąd: Numer reguły musi być z przedziału 0-255.")
            sys.exit()

        width = int(input("Podaj szerokość siatki (np. 101, 201) [domyślnie 201]: ") or 201)
        steps = int(input("Podaj liczbę kroków/generacji (np. 50, 100) [domyślnie 100]: ") or 100)

        print("\nWybierz stan początkowy:")
        print("1. Pojedynczy impuls na środku (Center)")
        print("2. Stan w pełni losowy (Random)")
        start_choice = input("Twój wybór (1/2) [domyślnie 1]: ") or "1"

        random_start = True if start_choice == "2" else False

        return rule_number, width, steps, random_start

    except ValueError:
        print("Błąd: Wprowadzono niepoprawne dane. Użyj liczb całkowitych.")
        sys.exit()


# ---- START PROGRAMU ----
if __name__ == "__main__":
    # 1. Pobranie parametrów z terminala
    rule, w, s, is_random = main_menu()

    print("\nGenerowanie symulacji... Proszę czekać.")

    # 2. Obliczenia fizyki / logiki automatu
    grid_data = simulate_eca(rule_number=rule, width=w, steps=s, random_start=is_random)

    # 3. Konfiguracja animacji
    fig, ax = plt.subplots(figsize=(12, 6))
    title_mode = "Losowy start" if is_random else "Impuls centralny"
    ax.set_title(f"Reguła {rule} | Szerokość: {w} | Kroków: {s} | {title_mode}")
    ax.axis('off')

    display_grid = np.zeros((s, w), dtype=np.uint8)
    im = ax.imshow(display_grid, cmap='binary', interpolation='nearest', vmin=0, vmax=1)


    def update(frame):
        display_grid[frame] = grid_data[frame]
        im.set_data(display_grid)
        return [im]


    ani = animation.FuncAnimation(fig, update, frames=s, interval=50, blit=True, repeat=False)

    plt.show()
