# Symulacja protokołu BB84 (QKD) z korekcją błędów Cascade

Projekt przedstawia realistyczną symulację protokołu kwantowej dystrybucji klucza **BB84** (Quantum Key Distribution) napisaną w języku Python. Oprócz podstawowej wymiany kubitów między Alicją a Bobem, symulacja uwzględnia niedoskonałości fizyczne (szum kanału kwantowego, ciemne zliczenia detektorów), potencjalny podsłuch ze strony Ewy (atak *intercept-resend*) oraz klasyczny protokół korekcji błędów **Cascade**.

## Główne funkcjonalności

* **Modelowanie kubitów:** Implementacja stanów kwantowych ($|0\rangle, |1\rangle, |+\rangle, |-\rangle$) oraz pomiaru z kolapsem funkcji falowej przy użyciu biblioteki `NumPy`.
* **Realistyczny kanał kwantowy:** Symulacja szumu w kanale transmisyjnym (`channel_noise`), który losowo zaburza stan przesyłanych kubitów.
* **Niedoskonałości detektorów:** Uwzględnienie zjawiska ciemnych zliczeń (`dark_counts`) po stronie odbiorcy (Boba).
* **Symulacja podsłuchu (Ewa):** Możliwość włączenia ataku typu *intercept-resend*, w którym Ewa przechwytuje, mierzy i przesyła dalej kubity.
* **Analiza QBER:** Obliczanie kwantowej stopy błędów bitowych (Quantum Bit Error Rate) na próbce testowej i automatyczne odrzucanie klucza po przekroczeniu progu bezpieczeństwa (11%).
* **Korekcja błędów (Cascade):** Implementacja uproszczonego protokołu Cascade z podziałem na bloki, sprawdzaniem parzystości i wyszukiwaniem binarnym błędów (bisekcją).

## Struktura projektu

```text
.
├── main.py                              # Główny skrypt uruchamiający symulację i weryfikację
├── Hosts/
│   ├── Alice.py                         # Nadawca: generowanie losowych bitów, baz i kubitów
│   ├── Bob.py                           # Odbiorca: pomiar kubitów z uwzględnieniem dark counts
│   └── Eve.py                           # Podsłuchujący: przechwytywanie i pomiar kubitów
├── Quantum/
│   ├── Qubit.py                         # Reprezentacja kubitu i logika pomiaru kwantowego
│   └── QuantumChannel.py                # Symulacja transmisji i szumu w kanale
└── error_corection/
    └── error_correction.py              # Algorytm korekcji błędów Cascade
```

## Wymagania i instalacja

Projekt wymaga zainstalowanego **Pythona 3.x** oraz biblioteki `numpy`.

1. Sklonuj repozytorium lub pobierz pliki projektu.
2. Zainstaluj wymaganą bibliotekę:

```bash
pip install numpy
```

## Uruchomienie

Aby uruchomić symulację z domyślnymi parametrami, wykonaj w terminalu:

```bash
python main.py
```

### Konfiguracja parametrów

Parametry symulacji można łatwo dostosować w pliku `main.py`, modyfikując wywołanie funkcji `run_realistic_bb84`:

```python
a_key, b_key = run_realistic_bb84(
    num_qubits=800,      # Liczba kubitów generowanych przez Alicję
    eve_present=False,   # Czy Ewa podsłuchuje transmisję (True / False)
    channel_noise=0.04,  # Prawdopodobieństwo zakłócenia kubitu w kanale (4%)
    dark_counts=0.01     # Prawdopodobieństwo błędu detektora Boba (1%)
)
```

W pliku `error_corection/error_correction.py` można dodatkowo zmienić liczbę iteracji (`passes`) oraz początkowy rozmiar bloku (`initial_block_size`) dla algorytmu Cascade.

## Jak działa symulacja?

1. **Generowanie i transmisja:** Alicja losuje bity i bazy, przygotowuje kubity i wysyła je przez zaszumiony `QuantumChannel`.
2. **Podsłuch (opcjonalnie):** Jeśli `eve_present=True`, Ewa mierzy kubity w losowych bazach, nieodwracalnie zaburzając część stanów.
3. **Pomiar i przesiewanie (Sifting):** Bob mierzy otrzymane kubity w losowych bazach. Alicja i Bob zachowują tylko te bity, dla których użyli tej samej bazy.
4. **Estymacja QBER:** Połowa przesianego klucza służy jako próbka testowa. Jeśli poziom błędów przekracza **11%**, protokół alarmuje o możliwym podsłuchu i odrzuca klucz.
5. **Korekcja błędów:** Pozostała część klucza trafia do algorytmu Cascade, który iteracyjnie tasuje bity, dzieli je na bloki i poprawia błędy poprzez porównywanie parzystości.
6. **Weryfikacja końcowa:** Skrypt sprawdza, czy klucze Alicji i Boba są w 100% identyczne.

## Przykładowy wynik działania

```text
--- Simulation Start (Qubits: 800, Eavesdropping: False) ---
Sifted key length: 404 bits
Errors in test sample: 5/202 (QBER: 2.48%)
SUCCESS: QBER is acceptable. Passing key to error correction...

Number of physical errors to fix via Cascade: 4 (out of 202 bits)
Starting error correction...
Pass 1: found and fixed 4 errors. (Block size: 8)
Keys are 100% identical after 1 passes!

--- FINAL VERIFICATION ---
FULL SUCCESS: The final key for Alice and Bob is 100% identical and secure!
```
