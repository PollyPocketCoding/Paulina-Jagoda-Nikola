import random

def losuj():
  liczba_pierwsza = str(random.randint(1,9))
  liczba_druga = str(random.randint(0,9))
  liczba_trzecia = str(random.randint(0,9))
  liczba_czwarta = str(random.randint(0,9))
  return liczba_pierwsza + liczba_druga + liczba_trzecia + liczba_czwarta

uklad = losuj()
