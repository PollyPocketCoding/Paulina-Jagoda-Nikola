def pobierz_strzal():
  while True:
    strzal = input("Podaj 4-cyfrową liczbę (pierwsza cyfra 1-9): ").strip()
    if len(strzal) == 4 and strzal.isdigit() and strzal[0] != "0":
      return strzal
    print("Nieprawidłowy format. Wpisz dokładnie 4 cyfry, bez zera na początku.")


def porownaj_uklady(wylosowany, strzal):
  trafienia_pozycje = []
  nietrafienia = []

  for indeks, (cyfra_strzal, cyfra_uklad) in enumerate(
      zip(strzal, wylosowany), start=1
  ):
    if cyfra_strzal == cyfra_uklad:
      trafienia_pozycje.append({
          "pozycja": indeks,
          "cyfra": cyfra_strzal,
          "oczekiwana": cyfra_uklad,
      })
    else:
      nietrafienia.append({
          "pozycja": indeks,
          "podana": cyfra_strzal,
          "oczekiwana": cyfra_uklad,
      })

  return trafienia_pozycje, nietrafienia
