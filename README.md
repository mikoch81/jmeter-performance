# JMeter Performance Pack

Portfolio mini-project pokazujacy, jak przygotowac szybki pakiet testow wydajnosciowych dla endpointu backendowego bez potrzeby dostepu do zewnetrznego srodowiska.

## Co dostaje klient

- gotowy plan JMeter dla kluczowego endpointu,
- lokalny mock API do odtworzenia scenariusza wydajnosciowego,
- dane scenariuszy do szybkiej zmiany obciazenia,
- baze pod raportowanie wynikow i dalszy tuning SLA.

## Co pokazuje to repo

- mock API zwracajace syntetyczne dane biznesowe,
- plan JMeter dla endpointu `/api/account-summary`,
- asercje statusu i zawartosci odpowiedzi,
- prosty zestaw scenariuszy oparty o CSV,
- lokalne uruchomienie bez testowania cudzych systemow.

## Stack

- Apache JMeter
- Python 3
- lokalne HTTP API

## Uruchomienie lokalne

Start mock API:

```bash
python3 mock-api/server.py
```

Uruchomienie planu JMeter, jesli JMeter jest zainstalowany lokalnie:

```bash
jmeter -n -t test-plans/account-summary-baseline.jmx -l results/account-summary-results.jtl -e -o results/dashboard
```

Mozesz tez uzyc helpera:

```bash
chmod +x run-demo.sh
./run-demo.sh
```

## Dlaczego to jest wartosciowe portfolio

To repo dobrze sprzedaje usluge typu "Performance Baseline Pack" dla zespolow, ktore chca:

- szybko ocenic zachowanie krytycznego endpointu pod obciazeniem,
- pokazac podstawowy proces performance engineering bez zewnetrznej infrastruktury,
- miec punkt startowy do dalszych testow JMeter i raportowania.

## Struktura

- `mock-api/server.py` - lokalny serwer z endpointami demo,
- `test-plans/account-summary-baseline.jmx` - plan testow JMeter,
- `data/scenarios.csv` - dane scenariuszy,
- `run-demo.sh` - pomocnicze uruchomienie lokalne,
- `results/` - katalog na JTL i dashboard.

## Bezpieczenstwo i etyka

Repo sluzy wylacznie do lokalnych testow na syntetycznych danych. Nie jest przeznaczone do odpalania obciazenia na systemach zewnetrznych bez formalnej zgody.
