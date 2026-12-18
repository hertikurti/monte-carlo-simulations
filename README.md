# Simulime Monte Carlo

Koncepte të probabilitetit dhe statistikës të vizualizuara me metodën Monte Carlo në Python.

**Përmbajtja:** [1. Vlerësimi i π](#1-vlerësimi-i-numrit-π) · [2. Monty Hall](#2-problemi-monty-hall) · [3. Teorema Qendrore Limite](#3-teorema-qendrore-limite)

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

## 3. Teorema Qendrore Limite

### Ideja
Nga një shpërndarje çfarëdo marrim mostra me madhësi n dhe llogarisim mesataren e secilës. Teorema thotë se, kur n rritet, mesataret ndjekin shpërndarjen normale **N(μ, σ/√n)**, pavarësisht formës së shpërndarjes fillestare.

E provojmë me dy shpërndarje shumë të ndryshme, me 10,000 mostra për çdo n.

### Shpërndarja eksponenciale (e anuar)

![TQL: eksponenciale](images/clt_exponential.png)

| n  | Mesatarja | Dev. std (simulim) | Teoria σ/√n |
|---:|----------:|-------------------:|------------:|
| 1  | 0.9887    | 0.9925             | 1.0000      |
| 2  | 1.0065    | 0.7213             | 0.7071      |
| 5  | 1.0032    | 0.4483             | 0.4472      |
| 30 | 0.9977    | 0.1832             | 0.1826      |

### Shpërndarja uniforme (simetrike)

![TQL: uniforme](images/clt_uniform.png)

| n  | Mesatarja | Dev. std (simulim) | Teoria σ/√n |
|---:|----------:|-------------------:|------------:|
| 1  | 0.4971    | 0.2882             | 0.2887      |
| 2  | 0.5027    | 0.2029             | 0.2041      |
| 5  | 0.5014    | 0.1304             | 0.1291      |
| 30 | 0.4996    | 0.0526             | 0.0527      |

### Vëzhgime
- Mesatarja e mesatareve mbetet gjithmonë pranë μ, ndërsa devijimi standard ndjek saktë σ/√n.
- Uniformja bëhet normale shumë më shpejt se eksponencialja, sepse është simetrike. Asimetria e mesatares zvogëlohet si (asimetria fillestare)/√n: për eksponencialen (asimetri 2), me n = 30 mbetet ende rreth 0.37.
- Prandaj "rregulli" n ≥ 30 nuk vlen gjithmonë: shpërndarjet e anuara kërkojnë mostra më të mëdha.

## Konceptet e përdorura
- Ligji i numrave të mëdhenj
- Gabimi standard dhe luhatjet e rastësishme
- Teorema Qendrore Limite
- Llogaritje të vektorizuara me NumPy (pa cikle `for`)
- Riprodhueshmëri me `seed` të fiksuar

## Si ta ekzekutosh

```bash
git clone https://github.com/hertikurti/monte-carlo-simulations.git
cd monte-carlo-simulations
python3 -m venv .venv
source .venv/bin/activate
pip install -r requirements.txt
python pi_estimation.py
python monty_hall.py
python central_limit_theorem.py
```

## Teknologjitë
Python · NumPy · Matplotlib