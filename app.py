from flask import Flask, request, jsonify, render_template_string
from Detector import check_url, ml_check

app = Flask(__name__)

HTML = """
<!DOCTYPE html>
<html>
<head>
    <title>PhishGuard</title>
    <style>
        body { background: #0a0e1a; color: white; 
               font-family: Arial; text-align: center; padding: 50px; }
        h1   { color: #00d4aa; font-size: 48px; }
        input { padding: 12px; width: 400px; 
                background: #152035; color: white;
                border: 1px solid #1e3a5f; border-radius: 8px; }
        button { padding: 12px 24px; background: #00d4aa; 
                 color: black; border: none; border-radius: 8px;
                 font-weight: bold; cursor: pointer; margin-left: 8px; }
        #result { margin-top: 30px; padding: 20px; 
                  border-radius: 12px; display: none; }
    </style>
</head>
<body>
    <h1>🛡 PhishGuard</h1>
    <p style="color:#7a8fa6">Enter a URL to check if it's safe</p>

    <input type="text" id="urlInput" placeholder="https://example.com" />
    <button onclick="scan()">Scan</button>

    <div id="result"></div>

    <script>
    async function scan() {
        const url = document.getElementById('urlInput').value;
        const res = await fetch('/analyze', {
            method: 'POST',
            headers: {'Content-Type': 'application/json'},
            body: JSON.stringify({url: url})
        });
        const data = await res.json();

        const colors = {
            'PHISHING':   '#ff4466',
            'SUSPICIOUS': '#ffb347',
            'LOOKS SAFE': '#00d4aa'
        };

        const col = colors[data.verdict] || '#fff';
        document.getElementById('result').style.display = 'block';
        document.getElementById('result').style.border = '2px solid ' + col;
        document.getElementById('result').innerHTML = `
            <h2 style="color:${col}">${data.verdict}</h2>
            <p>Risk Score: <b style="color:${col}">${data.score} / 100</b></p>
            <p>ML Prediction: <b style="color:${col}">${data.ml_verdict}</b></p>
        `;
    }
    </script>
</body>
</html>
"""

@app.route('/')
def index():
    return render_template_string(HTML)

@app.route('/analyze', methods=['POST'])
def analyze():
    data          = request.get_json()
    url           = data.get('url', '').strip()
    score, verdict = check_url(url)
    ml_verdict    = ml_check(url)
    verdict_clean = verdict.replace("⚠️  ", "").replace("🟡 ", "").replace("✅ ", "")
    return jsonify({
        "score":      score,
        "verdict":    verdict_clean,
        "ml_verdict": ml_verdict
    })

if __name__ == '__main__':
    print("Starting PhishGuard at http://localhost:5000")
    app.run(host='0.0.0.0', port=5000)
