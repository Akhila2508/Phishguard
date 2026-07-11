from sklearn.ensemble import RandomForestClassifier

# Training data
X = [
    [120, 6, 0, 3], [95, 5, 0, 2], [80, 4, 0, 2],
    [110, 6, 0, 3], [75, 3, 0, 1],
    [22, 1, 1, 0],  [30, 2, 1, 0], [18, 1, 1, 0],
    [45, 2, 1, 0],  [35, 2, 1, 0],
]
y = [1, 1, 1, 1, 1, 0, 0, 0, 0, 0]

ml_model = RandomForestClassifier()
ml_model.fit(X, y)

def ml_check(url):
    has_https   = int(url.startswith("https://"))
    dot_count   = url.count(".")
    url_length  = len(url)
    keywords    = ["login","verify","secure","account","banking"]
    keyword_count = sum(1 for k in keywords if k in url.lower())

    features = [[url_length, dot_count, has_https, keyword_count]]
    result   = ml_model.predict(features)
    return "PHISHING" if result[0] == 1 else "SAFE"
def check_url(url):
    # paste all your checks here
    has_https = url.startswith("https://")
    has_at = "@" in url
    is_long = len(url) > 75
    keywords = ["login", "verify", "secure", "account", "update", "confirm", "banking"]
    has_keyword = any(word in url.lower() for word in keywords)
    dot_count = url.count(".")
    too_many_dots = dot_count > 3

    score = 0
    if not has_https:   score += 20
    if has_at:          score += 30
    if is_long:         score += 25
    if has_keyword:     score += 20
    if too_many_dots:   score += 20

    if score >= 40:     verdict = "⚠️  SUSPICIOUS"
    elif score >= 20:   verdict = "🟡 BORDERLINE"
    else:               verdict = "✅ LOOKS SAFE"

    return score, verdict

# Test list
urls = [
    "https://google.com",
    "http://paypal-login@secure-verify.com/account",
    "https://this-is-a-very-long-suspicious-url-that-keeps-going-and-going.com/login",
    "https://paypal.secure.verify.login.com",
    "https://github.com",
    "http://192.168.1.1/login",
]

print(f"{'URL':<55} {'Score':<8} Verdict")
print("-" * 80)

for url in urls:
    score, verdict = check_url(url)
    print(f"{url:<55} {score:<8} {verdict}")