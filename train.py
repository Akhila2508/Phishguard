from sklearn.ensemble import RandomForestClassifier

# Training data — [url_length, dot_count, has_https, keyword_count] → label
# 1 = phishing, 0 = legit
X = [
    # Phishing examples
    [120, 6, 0, 3],
    [95,  5, 0, 2],
    [80,  4, 0, 2],
    [110, 6, 0, 3],
    [75,  3, 0, 1],

    # Legit examples
    [22,  1, 1, 0],
    [30,  2, 1, 0],
    [18,  1, 1, 0],
    [45,  2, 1, 0],
    [35,  2, 1, 0],
]

y = [1, 1, 1, 1, 1,   # phishing
     0, 0, 0, 0, 0]   # legit

# Train the model
model = RandomForestClassifier()
model.fit(X, y)

print("Model trained! Testing...")

# Test it
test_url_features = [120, 6, 0, 3]   # looks phishy
result = model.predict([test_url_features])
print("Prediction:", "PHISHING" if result[0] == 1 else "SAFE")
# Test multiple URLs
test_cases = [
    {"features": [22, 1, 1, 0],  "label": "google.com"},
    {"features": [120, 6, 0, 3], "label": "paypal-login@secure-verify.com"},
    {"features": [40, 2, 1, 0],  "label": "github.com"},
    {"features": [95, 5, 0, 2],  "label": "paypal.secure.verify.login.com"},
]

print("\n--- ML Model Results ---")
for test in test_cases:
    result = model.predict([test["features"]])
    verdict = "PHISHING" if result[0] == 1 else "SAFE"
    print(f"{test['label']:<45} → {verdict}")