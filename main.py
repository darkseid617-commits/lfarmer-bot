from flask import Flask, request, render_template_string
import requests
import time
import ipaddress
import socket
from urllib.parse import urlparse

app = Flask(__name__)

def check_url(url):
    try:
        parsed = urlparse(url)

        if parsed.scheme not in ("http", "https") or not parsed.hostname:
            return "Invalid URL"

        addresses = socket.getaddrinfo(
            parsed.hostname, None, type=socket.SOCK_STREAM
        )

        for address in addresses:
            ip = ipaddress.ip_address(address[4][0])
            if not ip.is_global:
                return "Private or restricted address blocked"

        start = time.time()

        response = requests.get(
            url,
            timeout=10,
            allow_redirects=True,
            stream=True,
            headers={"User-Agent": "LFarmer-LinkChecker/3.0"}
        )

        elapsed = round((time.time() - start) * 1000)

        result = {
            "status": response.status_code,
            "time": elapsed,
            "redirect": response.url
        }

        response.close()
        return result

    except Exception:
        return "Unable to reach website"

HTML = """
<!DOCTYPE html>
<html>
<head>
<title>LFarmer v3.0</title>
<meta name="viewport" content="width=device-width, initial-scale=1">
<style>
body {
    background:#0b1120;
    color:white;
    font-family:Arial;
    padding:25px;
    text-align:center;
}
.card {
    background:#162238;
    padding:25px;
    border-radius:15px;
    max-width:600px;
    margin:30px auto;
}
input {
    width:90%;
    padding:14px;
    border-radius:8px;
    margin:15px 0;
}
button {
    padding:14px 25px;
    background:#10b981;
    border:0;
    border-radius:8px;
}
</style>
</head>
<body>
<h1>🌱 LFarmer</h1>
<p>Cloud Link Management Platform</p>

<div class="card">
<h2>URL Status Checker</h2>
<form method="POST">
<input type="url" name="url"
placeholder="https://example.com" required>
<br>
<button>Check Website</button>
</form>

{% if result %}
<h3>Result</h3>
<pre>{{ result }}</pre>
{% endif %}
</div>
</body>
</html>
"""

@app.route("/", methods=["GET", "POST"])
def home():
    result = ""

    if request.method == "POST":
        url = request.form.get("url", "").strip()
        result = check_url(url)

    return render_template_string(HTML, result=result)

if __name__ == "__main__":
    app.run(host="0.0.0.0", port=8080)
