strzal = pobierz_strzal()

trafienia, nietrafienia = porownaj_uklady(uklad, strzal)

print(f"\nWylosowany układ: {uklad}")
print(f"Twój strzał:       {strzal}")
print(f"Liczba trafień na pozycjach: {len(trafienia)}")
print(f"Liczba nietrafień:           {len(nietrafienia)}")

print("\nLista trafień (pozycja i cyfra):")
for item in trafienia:
  print(f"  - Pozycja {item['pozycja']}: trafiona cyfra {item['cyfra']}")

print("\nLista nietrafień (pozycja, podana cyfra -> oczekiwana):")
for item in nietrafienia:
  print(
      f"  - Pozycja {item['pozycja']}: podano {item['podana']}, a powinno być"
      f" {item['oczekiwana']}"
