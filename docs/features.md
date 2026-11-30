# Cechy

Zmienne społeczno-ekonomiczne dostępne do modelowania. Wartości są przechowywane jako fakty ze
źródła w `core.socioeconomic_observations`: jeden wiersz na gminę, zmienną i rok. Pipeline'y
opisuje `docs/ingestion.md`.

## Przegląd

| Cecha (`code`) | Źródło | Lata w bazie | Jednostka | Uwagi |
|---|---|---|---|---|
| `registered_unemployed_working_age_share` | GUS/BDL P2670 | 2014–2025 | % (punkty procentowe) | To nie jest oficjalna stopa bezrobocia. Bezrobocie na wsi jest zaniżone. |
| `municipality_pit_share_per_resident` | GUS/BDL P2627, zmienna 149128 | 2014–2025 (plik raw: 2010–2025) | zł na mieszkańca, nominalnie | **2022 nie nadaje się do użycia** (ranking gmin wymieszany). 2025 ściśnięty po zmianie ustawy o dochodach JST. Złotówek z różnych lat nie da się porównywać. |

## Szczegóły

### `registered_unemployed_working_age_share`

Odsetek zarejestrowanych bezrobotnych wśród ludności w wieku produkcyjnym. Oficjalnej stopy
bezrobocia rejestrowanego GUS nie publikuje dla gmin, więc to najbliższa dostępna miara; obie
mają ten sam licznik.

- Pokrycie: każda cała gmina w każdym roku; 29 732 obserwacje.
- Rolnik z gospodarstwem zwykle nie może zarejestrować się jako bezrobotny, więc gminy wiejskie
  wyglądają lepiej, niż jest naprawdę.
- Mediana w kraju spadła z 8,3% (2014) do około 4% (2022); gminy porównujemy w obrębie jednego
  roku, a nie surowe wartości między latami.

### `municipality_pit_share_per_resident`

Udział gminy w podatku dochodowym od osób fizycznych (PIT) płaconym przez jej mieszkańców, na
mieszkańca. Przybliżenie dochodów mieszkańców: dochodu rozporządzalnego ani wynagrodzeń GUS nie
publikuje dla gmin.

- Pokrycie: każda cała gmina w każdym roku; 29 731 obserwacji (Boguszów-Gorce 2019 to luka w
  źródle zapisana jako zero i nie jest przechowywana).
- **2022:** ranking gmin zgadza się z 2021 i 2023 tylko w około 0,46, a w każdej innej parze
  sąsiednich lat w około 0,98, więc wartości z 2022 nie odzwierciedlają dochodów mieszkańców.
  Zamiast nich używamy 2021.
- **2025:** ranking jest zachowany (około 0,95 z 2024), ale różnice między gminami maleją po
  nowej ustawie o dochodach JST. Używamy pozycji w rankingu, a nie kwot.
- Poziomy zmieniają się z inflacją, wzrostem płac i reformami podatkowymi (spadek w 2023, skoki
  w 2024 i 2025), więc sensowne są tylko porównania w obrębie jednego roku.
- Lata 2010–2013 są tylko w pliku raw: 6–12 kodów rocznie zmieniło typ przed 2014 i nie ma ich
  w słowniku regionów.
- Korelacja z bezrobociem w 2022 jest słaba (około −0,22), więc obie cechy niosą różne
  informacje.

## Planowana reguła budowy cech

Jeszcze niezaimplementowana; zostanie zastosowana przy budowie zbioru danych w `packages/ml`:

- Dla wyborów w roku `Y` bierzemy wartość z roku `Y - 1`; dla PIT rok 2022 zastępujemy 2021.
- Każdą wartość zamieniamy na percentyl gminy w danym roku, żeby inflacja, trendy krajowe i
  zmiany rozrzutu nie przedostawały się do modelu.
- Cechy łączymy z wyborami po regionie kanonicznym, żeby gminy, które zmieniły typ, zachowały
  swoją historię.
