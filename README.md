# Cybersecurity Threat Simulation & Analytics Toolkit

A Python toolkit that **simulates common cyberattack scenarios, classifies them with a
machine-learning model, and visualizes the results through an interactive dashboard.**
Built as a hands-on exploration of how security teams detect threats and choose
appropriate defenses — everything runs on synthetic, simulated data, so it's safe to
run and study without touching any real systems.

> ⚠️ **Educational / defensive use only.** This project models attacks with randomized,
> synthetic data to study *detection and mitigation*. It contains no exploit code and
> cannot be used to attack real systems.

---

## What it does

- **Simulates 15+ attack types** — phishing, DDoS, SQL injection, brute force,
  zero-day, MITM, XSS, DNS spoofing, privilege escalation, ransomware, botnets,
  insider threats, supply-chain attacks, and more.
- **Classifies threats with ML** — a scikit-learn `MLPClassifier` (neural network)
  trained on simulated event features to predict attack type, with accuracy,
  confusion-matrix, and classification-report output.
- **Recommends defenses** — each attack type maps to appropriate countermeasures
  (encryption schemes, access controls, monitoring strategies such as AES/RSA,
  DNSSEC, RBAC, Zero Trust, WAF, code signing).
- **Interactive dashboard** — an `ipywidgets` control panel to trigger scenarios and
  inspect metrics live inside Jupyter.
- **Visual analytics** — matplotlib/seaborn charts of attack frequency, latency,
  packet loss, and anomaly scores.
- **Lightweight API layer** — Flask endpoints expose simulation metrics as JSON.

## Tech stack

`Python` · `scikit-learn` · `pandas` · `NumPy` · `matplotlib` · `seaborn` ·
`ipywidgets` · `Flask` · `Jupyter / IPython`

## Project structure

| Module | Role |
|---|---|
| `dashboard.py` | Interactive `ipywidgets` control panel — the main entry point |
| `demo_pipeline.py` | End-to-end demo: runs scenarios, logs events, shows metrics |
| `ml_utilities.py` | Trains & evaluates the `MLPClassifier` threat model |
| `attack_vectors.py` | Catalog and visualization of individual attack vectors |
| `multiple_threats.py` | Multi-threat / blended-attack scenarios |
| `dns_spoofing_escalation.py` | DNS spoofing + privilege-escalation scenario |
| `sentinel_hub.py` | Aggregates and monitors simulated security events |
| `lockdowns.py` | Defensive-response logic and encryption recommendations |
| `core_utilities.py` | Shared helpers, preprocessing, and Flask endpoints |
| `global_config.py` | Central configuration and constants |
| `environment_setup.py` | Logging and runtime environment setup |
| `cache_emphasis.py` | Caching-layer demonstration |
| `attack_simulations_1.py`, `attack_simulations_2.py` | Standalone simulation scripts |

## Getting started

```bash
# 1. Clone
git clone https://github.com/ArmaanAgarwal/cybersec-toolkit.git
cd cybersec-toolkit

# 2. (Recommended) create a virtual environment
python -m venv .venv
source .venv/bin/activate        # Windows: .venv\Scripts\activate

# 3. Install dependencies
pip install -r requirements.txt
```

## Usage

The toolkit is designed to run in **Jupyter**, since the dashboard and charts render inline:

```bash
jupyter notebook
```

Then, in a notebook cell:

```python
# Launch the interactive dashboard
%run dashboard.py

# Or run the full demo pipeline end to end
%run demo_pipeline.py

# Or train and evaluate the ML threat classifier
%run ml_utilities.py
```

## What this project demonstrates

- Applied **machine learning** for classification (feature preprocessing, train/test
  split, neural-network training, evaluation metrics).
- **Data visualization** and exploratory analysis with pandas/seaborn.
- Building an **interactive tool** rather than a one-off script.
- Domain modeling of a security problem space (attacks → indicators → defenses).

## License

Released under the [MIT License](LICENSE).
