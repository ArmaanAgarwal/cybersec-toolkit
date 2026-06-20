#!/usr/bin/env bash
# Run this from INSIDE your cybersec-toolkit repo:  bash apply_cleanup.sh
set -e
if [ ! -d .git ]; then echo "Run this from the root of the cybersec-toolkit repo."; exit 1; fi

echo "==> creating polish branch"
git checkout -b polish 2>/dev/null || git checkout polish

echo "==> renaming files to proper .py modules (history preserved)"
rename() { [ -f "$1" ] && git mv "$1" "$2" || echo "  skip: $1 not found"; }
rename Dashboard dashboard.py
rename DemoPipeline demo_pipeline.py
rename MachineLearningUtilities ml_utilities.py
rename AttackVectors attack_vectors.py
rename MultipleThreats multiple_threats.py
rename DNSSpoofingandEscalation dns_spoofing_escalation.py
rename SentinelHub sentinel_hub.py
rename Lockdowns lockdowns.py
rename CoreUtilityFunctions core_utilities.py
rename GlobalConfig global_config.py
rename EnvironmentSetup environment_setup.py
rename CacheEmphasis cache_emphasis.py
rename attack_simulations1 attack_simulations_1.py
rename attack_simulations2 attack_simulations_2.py

echo "==> writing README.md"
cat > README.md << 'DOC_EOF'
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
DOC_EOF

echo "==> writing requirements.txt"
cat > requirements.txt << 'DOC_EOF'
# Core data / ML
numpy
pandas
scikit-learn
joblib

# Visualization
matplotlib
seaborn

# Interactive dashboard / notebook
ipywidgets
ipython
jupyter

# Lightweight API layer
flask

# Progress bars
tqdm
DOC_EOF

echo "==> writing .gitignore"
cat > .gitignore << 'DOC_EOF'
# Python
__pycache__/
*.py[cod]
*.egg-info/
.eggs/
build/
dist/

# Virtual environments
.venv/
venv/
env/

# Jupyter
.ipynb_checkpoints/

# Models / logs / artifacts
*.joblib
*.pkl
*.log
cyber_model.log

# OS / editor
.DS_Store
Thumbs.db
.vscode/
.idea/
DOC_EOF

echo "==> writing LICENSE"
cat > LICENSE << 'DOC_EOF'
MIT License

Copyright (c) 2026 Armaan Agarwal

Permission is hereby granted, free of charge, to any person obtaining a copy
of this software and associated documentation files (the "Software"), to deal
in the Software without restriction, including without limitation the rights
to use, copy, modify, merge, publish, distribute, sublicense, and/or sell
copies of the Software, and to permit persons to whom the Software is
furnished to do so, subject to the following conditions:

The above copyright notice and this permission notice shall be included in all
copies or substantial portions of the Software.

THE SOFTWARE IS PROVIDED "AS IS", WITHOUT WARRANTY OF ANY KIND, EXPRESS OR
IMPLIED, INCLUDING BUT NOT LIMITED TO THE WARRANTIES OF MERCHANTABILITY,
FITNESS FOR A PARTICULAR PURPOSE AND NONINFRINGEMENT. IN NO EVENT SHALL THE
AUTHORS OR COPYRIGHT HOLDERS BE LIABLE FOR ANY CLAIM, DAMAGES OR OTHER
LIABILITY, WHETHER IN AN ACTION OF CONTRACT, TORT OR OTHERWISE, ARISING FROM,
OUT OF OR IN CONNECTION WITH THE SOFTWARE OR THE USE OR OTHER DEALINGS IN THE
SOFTWARE.
DOC_EOF

git add -A
echo ""
echo "==> done. Review with:  git status   and   git diff --cached"
echo "Then:  git commit -m \"Add docs, .py extensions, requirements, license\"  &&  git push -u origin polish"
