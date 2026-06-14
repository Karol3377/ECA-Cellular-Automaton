# Elementary Cellular Automaton (ECA) Simulator

Wydajny symulator Jednowymiarowych Elementarnych Automatów Komórkowych napisany w języku Python. Projekt pozwala na badanie ewolucji automatów (np. słynnej Reguły 30) w zależności od zadanych parametrów oraz warunków początkowych.

## Funkcje projektu
- **Szybkie obliczenia:** Wykorzystanie wektoryzacji i operacji macierzowych dzięki bibliotece `numpy`.
- **Periodyczne warunki brzegowe:** Topologiczne zapętlenie siatki (skrajna prawa komórka sąsiaduje ze skrajną lewą).
- **Interaktywność:** Możliwość konfiguracji numeru reguły (0-255), rozmiaru siatki oraz liczby kroków czasowych bezpośrednio z poziomu terminala.
- **Konfigurowalny stan początkowy:** Wybór pomiędzy pojedynczym impulsem w centrum a stanem w pełni losowym.
- **Animacja na żywo:** Wizualizacja generowania kolejnych kroków czasowych linia po linii za pomocą `matplotlib`.

## Wymagania
Do uruchomienia projektu wymagany jest Python 3.x oraz instalacja poniższych bibliotek:
```bash
pip install numpy matplotlib
