# Simulime Monte Carlo

Koncepte të probabilitetit dhe statistikës të vizualizuara me metodën Monte Carlo në Python.

## 1. Vlerësimi i numrit π

### Ideja
Hedhim pika të rastësishme në katrorin [-1, 1] × [-1, 1]. Sipërfaqja e katrorit është 4, ndërsa ajo e rrethit me rreze 1 është π. Prandaj raporti i pikave që bien brenda rrethit është afërsisht π/4:

**π ≈ 4 × (pikat brenda rrethit / të gjitha pikat)**

![Pikat brenda dhe jashtë rrethit](images/pi_points.png)

### Rezultatet

| Numri i pikave | Vlerësimi i π | Gabimi |
|---------------:|--------------:|-------:|
| 100            | 3.12000       | 0.02159 |
| 1,000          | 3.08000       | 0.06159 |
| 10,000         | 3.12560       | 0.01599 |
| 100,000        | 3.14308       | 0.00149 |
| 1,000,000      | 3.14178       | 0.00019 |

![Konvergjenca e vlerësimit](images/pi_convergence.png)

### Vëzhgime
- Vlerësimi i afrohet π kur rritet numri i pikave (ligji i numrave të mëdhenj).
- Saktësia nuk përmirësohet çdo herë: me 1,000 pika gabimi doli më i madh se me 100, për shkak të rastësisë.
- Gabimi zvogëlohet afërsisht me 1/√n, pra për një shifër më shumë saktësi duhen rreth 100 herë më shumë pika.

## 2. Problemi Monty Hall

### Problemi
Në një lojë me 3 dyer, pas njërës është një makinë dhe pas dy të tjerave nga një dhi. Lojtari zgjedh një derë. Prezantuesi, që e di ku është makina, hap një nga dyert e tjera ku ka dhi dhe e pyet lojtarin nëse do të ndërrojë derën.

Intuita thotë 50/50, por në fakt **ndërrimi fiton 2/3 e herëve**. Zgjedhja e parë është e saktë vetëm 1/3 e herëve, ndërsa në 2/3 e rasteve dera e mbetur ka patjetër makinën.

### Simulimi
Funksioni `play_game` e simulon lojën hap pas hapi, me prezantuesin që hap një derë me dhi. Rezultati 2/3 nuk është vendosur në kod, por del nga vetë simulimi.

| Strategjia | Fitore (10,000 lojëra) | Teoria |
|-----------|-----------------------:|-------:|
| Qëndro    | 33.07%                 | 33.33% |
| Ndërro    | 65.97%                 | 66.67% |

![Përqindja e fitoreve](images/monty_hall_win_rates.png)

![Konvergjenca e strategjive](images/monty_hall_convergence.png)

### Vëzhgime
- Ndërrimi fiton rreth dy herë më shpesh se qëndrimi.
- Me 10,000 lojëra gabimi standard është rreth 0.47%. Diferenca nga teoria (0.7%) është rreth 1.5 gabime standarde, pra brenda luhatjeve normale të rastësisë.

## Si ta ekzekutosh

```bash
git clone https://github.com/hertikurti/monte-carlo-simulations.git
cd monte-carlo-simulations
python3 -m venv .venv
source .venv/bin/activate
pip install -r requirements.txt
python pi_estimation.py
python monty_hall.py
```

## Teknologjitë
Python · NumPy · Matplotlib

## Në vazhdim
- [x] Problemi Monty Hall
- [ ] Teorema Qendrore Limite