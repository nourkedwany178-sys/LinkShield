import os

import joblib
import pandas as pd
from flask import Flask, jsonify, render_template, request

from features import extract_features, find_reasons, get_host, is_known_site

app = Flask(__name__)
folder = os.path.dirname(os.path.abspath(__file__))
model = joblib.load(os.path.join(folder, "linkshield_model.pkl"))
columns = joblib.load(os.path.join(folder, "feature_columns.pkl"))

ADVICE = {
    "danger": "If someone you know sent it, their account may be hacked. Delete the message and don't enter any details.",
    "warn": "Open it only if you were expecting it. Never type a password or card number into it.",
    "safe": "No check is perfect. Still be careful if the message asks for money or passwords.",
}
TITLES = {
    "danger": ("Dangerous", "Don't open this link."),
    "warn": ("Suspicious", "Be careful with this one."),
    "safe": ("Looks safe", "No warning signs found."),
}


@app.route("/")
def home():
    return render_template("index.html")


@app.route("/check", methods=["POST"])
def check():
    url = (request.get_json(silent=True) or {}).get("url", "").strip()
    if "." not in url or " " in url or len(url) > 2000:
        return jsonify({"error": "That doesn't look like a link. Paste the full link, for example https://example.com"}), 400

    if is_known_site(url):
        return jsonify({"url": url, "score": 0, "level": "safe", "title": "Looks safe",
                        "line": "This is a well-known official website.",
                        "reasons": ["The link goes to the real " + get_host(url) + " website"],
                        "advice": ADVICE["safe"]})

    features = extract_features(url)
    row = pd.DataFrame([features])[columns]
    score = round(model.predict_proba(row)[0][1] * 100)

    if score > 70:
        level = "danger"
    elif score > 40:
        level = "warn"
    else:
        level = "safe"

    title, line = TITLES[level]
    reasons = find_reasons(url, features)
    if level == "safe" and not reasons:
        reasons = ["Normal structure for a website link", "No tricks or suspicious words found"]
    elif level == "safe":
        line = "Mostly fine, but keep the points below in mind."
    elif not reasons:
        reasons = ["The overall shape of this link is similar to many scam links we've seen"]

    return jsonify({"url": url, "score": score, "level": level, "title": title, "line": line,
                    "reasons": reasons, "advice": ADVICE[level]})


if __name__ == "__main__":
    app.run(host="0.0.0.0", port=int(os.environ.get("PORT", 5000)))
