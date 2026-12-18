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

## Si ta ekzekutosh

```bash
git clone https://github.com/hertikurti/monte-carlo-simulations.git
cd monte-carlo-simulations
python3 -m venv .venv
source .venv/bin/activate
pip install -r requirements.txt
python pi_estimation.py
```

## Teknologjitë
Python · NumPy · Matplotlib

## Në vazhdim
- [ ] Problemi Monty Hall
- [ ] Teorema Qendrore Limite