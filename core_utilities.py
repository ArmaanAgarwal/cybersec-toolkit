import logging
import random
import threading
from flask import Flask, jsonify
import seaborn as sns
from IPython.display import Markdown, display, clear_output
import pandas as pd
from sklearn.preprocessing import OneHotEncoder, StandardScaler
from sklearn.model_selection import train_test_split
import hashlib
from tqdm import tqdm
import numpy as np
from sklearn.neural_network import MLPClassifier
from sklearn.metrics import accuracy_score, classification_report, confusion_matrix
import joblib
import os
import matplotlib.pyplot as plt

# Logging setup
logging.basicConfig(
    filename="cyber_model.log",
    level=logging.INFO,
    format="%(asctime)s - %(levelname)s - %(message)s",
)
sns.set_theme(style="darkgrid")

# Flask setup
app = Flask(__name__)

# Threat metadata and encryption
THREAT_CATEGORIES = {
    "Phishing": 0,
    "Ransomware": 1,
    "DDoS": 2,
    "Man-in-the-Middle": 3,
    "SQL Injection": 4,
    "Zero-Day Exploit": 5,
    "Botnet": 6,
    "Trojan": 7,
    "Spoofing": 8,
    "Brute Force": 9,
    "XSS": 10,
    "DNS Spoofing": 11,
    "Privilege Escalation": 12,
    "Insider Threat": 13,
    "Replay Attack": 14,
    "Social Engineering": 15,
}

ENCRYPTION_ALGORITHMS = {
    "Phishing": ["AES", "RSA", "ECC"],
    "Ransomware": ["AES", "Blowfish", "RSA"],
    "DDoS": ["IPSec", "SSL/TLS"],
    "Man-in-the-Middle": ["SSL/TLS", "RSA", "ECC"],
    "SQL Injection": ["AES", "RSA"],
    "Zero-Day Exploit": ["RSA", "ECC", "AES"],
    "Botnet": ["SSL/TLS", "AES"],
    "Trojan": ["AES", "RSA"],
    "Spoofing": ["AES", "RSA", "SSL/TLS"],
    "Brute Force": ["RSA"],
    "XSS": ["Content-Security-Policy", "WAF"],
    "DNS Spoofing": ["DNSSEC", "SSL"],
    "Privilege Escalation": ["RBAC", "SELinux"],
    "Insider Threat": ["UBA", "Zero Trust"],
    "Replay Attack": ["Timestamps", "Nonces"],
    "Social Engineering": ["2FA", "User Training"],
}

# Logs
attack_logs = []


def generate_fake_ip():
    return f"10.{random.randint(0, 255)}.{random.randint(0, 255)}.{random.randint(1, 254)}"


def generate_fake_mac():
    return ":".join([f"{random.randint(0, 255):02x}" for _ in range(6)])


def display_encryption(attack_type):
    enc = ENCRYPTION_ALGORITHMS.get(attack_type, ["Unknown"])
    display(Markdown(f"**Recommended Encryption for `{attack_type}`:** `{', '.join(enc)}`"))
    return enc


def log_attack(attack_type, details):
    encryption = display_encryption(attack_type)
    entry = {
        "type": attack_type,
        "ip": generate_fake_ip(),
        "mac": generate_fake_mac(),
        "encryption": encryption,
        **details,
    }
    attack_logs.append(entry)
    logging.info(f"{attack_type} attack logged: {entry}")


# Flask API
@app.route("/")
def index():
    return "Cybersecurity Threat Logger is running!"


@app.route("/threats", methods=["GET"])
def get_threats():
    return jsonify({"threats": list(THREAT_CATEGORIES.keys())})


@app.route("/logs", methods=["GET"])
def get_logs():
    return jsonify(attack_logs)


# Start background server
PORT = random.randint(3000, 9999)


def run_app():
    app.run(port=PORT, host="0.0.0.0")


threading.Thread(target=run_app, daemon=True).start()
print(f"Your app is live at: http://localhost:{PORT}")


# Data generation
def generate_data(samples=1000):
    clear_output(wait=True)
    display(Markdown("### Generating Cyber Threat Dataset with Encryption Tags..."))

    rows = []
    for _ in tqdm(range(samples), desc="Synthesizing Attacks"):
        atk1 = random.choice(list(THREAT_CATEGORIES.keys()))
        atk2 = random.choice(list(THREAT_CATEGORIES.keys())) if random.random() < 0.2 else "None"
        encryption = ", ".join(ENCRYPTION_ALGORITHMS.get(atk1, ["None"]))

        row = [
            atk1,
            atk2,
            encryption,
            random.randint(100, 20000),
            round(random.uniform(0.2, 1.0), 2),
            random.randint(10, 500),
            random.randint(1, 10),
            random.randint(1, 500),
            round(random.uniform(0.0, 10.0), 2),
            random.randint(10, 250),
            random.randint(1, 100),
        ]
        rows.append(row)

    df = pd.DataFrame(
        rows,
        columns=[
            "Attack_Type1",
            "Attack_Type2",
            "Recommended_Encryption",
            "Traffic_Size",
            "Anomaly_Score",
            "Response_Time",
            "Impact_Severity",
            "Attack_Frequency",
            "Packet_Loss",
            "Latency",
            "Jitter",
        ],
    )
    df.to_csv("cyber_threats_dataset.csv", index=False)
    display(Markdown(f"**{samples} Threat Events Generated**"))
    return df


# Preprocess
def preprocess_data(df):
    display(Markdown("### Preprocessing Dataset..."))
    df.fillna("None", inplace=True)

    cat = df[["Attack_Type1", "Attack_Type2", "Recommended_Encryption"]].astype(str)
    enc = OneHotEncoder(sparse_output=False, handle_unknown="ignore")
    cat_encoded = enc.fit_transform(cat)

    num = df.drop(columns=["Attack_Type1", "Attack_Type2", "Recommended_Encryption"])
    scaler = StandardScaler()
    num_scaled = scaler.fit_transform(num)

    X = np.hstack((cat_encoded, num_scaled))
    y = df["Attack_Type1"].map(THREAT_CATEGORIES).fillna(-1).astype(int)

    if np.any(np.isnan(X)) or np.any(np.isnan(y)):
        raise ValueError("NaN values detected during preprocessing!")

    display(Markdown(f"Preprocessing Complete — `X: {X.shape}`, `y: {y.shape}`"))
    sample_hash = hashlib.sha256(str(X[:10]).encode()).hexdigest()
    print(f"Sample Hash: {sample_hash[:10]}...")
    return train_test_split(X, y, test_size=0.2, random_state=42), sample_hash


# Train Model
def train_model(X, y):
    display(Markdown("### Training AI Classifier..."))
    logging.info("Training started...")

    X_train, X_val, y_train, y_val = train_test_split(X, y, test_size=0.2, random_state=42)

    model = MLPClassifier(
        hidden_layer_sizes=(256, 128, 64),
        activation="relu",
        solver="adam",
        max_iter=2000,
        alpha=0.001,
        random_state=42,
    )

    try:
        model.fit(X_train, y_train)
        train_acc = accuracy_score(y_train, model.predict(X_train))
        val_acc = accuracy_score(y_val, model.predict(X_val))

        display(Markdown("**Model Training Complete**"))
        display(Markdown(f"**Training Accuracy:** `{train_acc:.2%}`"))
        display(Markdown(f"**Validation Accuracy:** `{val_acc:.2%}`"))

        os.makedirs("models", exist_ok=True)
        joblib.dump(model, "models/cyber_threat_model.pkl")
        logging.info("Model saved to disk.")

        y_pred = model.predict(X_val)
        cm = confusion_matrix(y_val, y_pred)

        plt.figure(figsize=(8, 6))
        sns.heatmap(cm, annot=True, fmt="d", cmap="coolwarm")
        plt.title("Confusion Matrix")
        plt.xlabel("Predicted")
        plt.ylabel("Actual")
        plt.tight_layout()
        plt.show()

        report = classification_report(y_val, y_pred, zero_division=0)
        print("Classification Report:\n", report)

    except Exception as e:
        logging.error(f"Training failed: {e}")
        display(Markdown(f"**Training Error:** `{str(e)}`"))
        return None

    return model


# Usage
if __name__ == "__main__":
    df = generate_data(500)
    (X_train, X_test, y_train, y_test), _ = preprocess_data(df)
    train_model(np.vstack((X_train, X_test)), np.hstack((y_train, y_test)))
