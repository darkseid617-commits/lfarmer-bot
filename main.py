from flask import Flask, request, render_template_string
from urllib.parse import urlparse

app = Flask(__name__)

HTML = """
<!DOCTYPE html>
<html>
<head>
    <title>LFarmer Bot</title>
    <meta name="viewport" content="width=device-width, initial-scale=1">
    <style>
        body {
            background: #101820;
            color: white;
            font-family: Arial;
            text-align: center;
            padding: 40px 15px;
        }
        h1 { color: #36d399; }
        input, button {
            padding: 14px;
            margin: 10px;
            border-radius: 8px;
            border: none;
        }
        button {
            background: #36d399;
            cursor: pointer;
        }
    </style>
</head>
<body>
    <h1>LFarmer Bot</h1>
    <p>Link Status Checker</p>

    <form method="POST">
        <input name="url" placeholder="Enter URL" required>
        <button type="submit">Check URL</button>
    </form>

    <h3>{{ result }}</h3>
</body>
</html>
"""

@app.route("/", methods=["GET", "POST"])
def home():
    result = ""

    if request.method == "POST":
        url = request.form.get("url", "").strip()
        parsed = urlparse(url)

        if parsed.scheme in ("http", "https") and parsed.hostname:
            result = "Valid URL format!"
        else:
            result = "Invalid URL!"

    return render_template_string(HTML, result=result)

if __name__ == "__main__":
    app.run(host="0.0.0.0", port=8080)
from flask import Flask, request, render_template_string
from urllib.parse import urlparse

app = Flask(__name__)

HTML = """
<!DOCTYPE html>
<html>
<head>
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>LFarmer Dashboard</title>

<style>
* { box-sizing: border-box; }

body {
    margin: 0;
    background: #0b1120;
    color: white;
    font-family: Arial, sans-serif;
}

header {
    padding: 22px;
    background: #111c30;
    border-bottom: 1px solid #26344c;
}

header h2 { color: #34d399; }

.container {
    max-width: 850px;
    margin: 40px auto;
    padding: 20px;
}

.card {
    background: #162238;
    padding: 25px;
    border-radius: 15px;
    margin-bottom: 20px;
    border: 1px solid #293750;
}

input {
    width: 100%;
    padding: 15px;
    margin: 15px 0;
    border-radius: 8px;
    border: 1px solid #334155;
    background: #0b1120;
    color: white;
}

button {
    padding: 14px 25px;
    background: #10b981;
    color: #06150f;
    border: none;
    border-radius: 8px;
    font-weight: bold;
}

.result {
    color: #34d399;
    margin-top: 20px;
}

footer {
    text-align: center;
    padding: 30px;
    color: #64748b;
}
</style>
</head>

<body>

<header>
<h2>🌱 LFarmer</h2>
<p>Cloud Link Management Dashboard</p>
</header>

<div class="container">

<div class="card">
<h2>Welcome to LFarmer</h2>
<p>Your cloud-based link management platform.</p>
</div>

<div class="card">
<h3>🔗 URL Validator</h3>

<form method="POST">
<input
type="url"
name="url"
placeholder="https://example.com"
required>

<button type="submit">Validate URL</button>
</form>

<div class="result">{{ result }}</div>
</div>

<div class="card">
<h3>⚡ Platform Status</h3>
<p>Cloud Hosting: Active</p>
<p>Application: Online</p>
<p>Version: 2.0</p>
</div>

</div>

<footer>
LFarmer © 2026 | Cloud Platform
</footer>

</body>
</html>
"""

@app.route("/", methods=["GET", "POST"])
def home():
    result = ""

    if request.method == "POST":
        url = request.form.get("url", "").strip()
        parsed = urlparse(url)

        if parsed.scheme in ("http", "https") and parsed.hostname:
            result = "✓ Valid URL format"
        else:
            result = "✗ Invalid URL"

    return render_template_string(HTML, result=result)


if __name__ == "__main__":
    app.run(host="0.0.0.0", port=8080)
