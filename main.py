import os
import time
import socket
import ipaddress
import psycopg
import requests

from flask import Flask, request, render_template_string
from urllib.parse import urlparse

app = Flask(__name__)

DATABASE_URL = os.environ.get("DATABASE_URL")

def init_db():
    with psycopg.connect(DATABASE_URL) as conn:
        conn.execute("""
            CREATE TABLE IF NOT EXISTS link_history (
                id SERIAL PRIMARY KEY,
                url TEXT NOT NULL,
                status TEXT,
                response_time INTEGER,
                checked_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
            )
        """)

def check_url(url):
    try:
        parsed = urlparse(url)

        if parsed.scheme not in ("http", "https") or not parsed.hostname:
            return None

        addresses = socket.getaddrinfo(
            parsed.hostname, None, type=socket.SOCK_STREAM
        )

        for address in addresses:
            if not ipaddress.ip_address(address[4][0]).is_global:
                return None

        start = time.time()

        response = requests.get(
            url,
            timeout=10,
            allow_redirects=False,
            stream=True
        )

        elapsed = int((time.time() - start) * 1000)
        status = response.status_code
        response.close()

        return status, elapsed

    except Exception:
        return None

HTML = """
<!DOCTYPE html>
<html>
<head>
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>LFarmer Dashboard</title>
<style>
body {
    background:#0b1120;
    color:white;
    font-family:Arial;
    padding:20px;
}
.card {
    background:#162238;
    padding:22px;
    border-radius:12px;
    margin:20px auto;
    max-width:750px;
}
input {
    width:90%;
    padding:13px;
    margin:12px 0;
}
button {
    padding:12px 25px;
    background:#10b981;
    border:0;
    border-radius:7px;
}
table {
    width:100%;
    text-align:left;
}
td, th {
    padding:10px;
    border-bottom:1px solid #334155;
}
</style>
</head>
<body>

<h1>🌱 LFarmer</h1>
<p>Cloud Link Management</p>

<div class="card">
<h2>URL Checker</h2>
<form method="POST">
<input type="url" name="url"
placeholder="https://example.com" required>
<br>
<button>Check URL</button>
</form>
{% if message %}
<p>{{ message }}</p>
{% endif %}
</div>

<div class="card">
<h2>Link History</h2>
<p>Total checks: {{ total }}</p>
<table>
<tr><th>URL</th><th>Status</th><th>Time</th></tr>
{% for row in history %}
<tr>
<td>{{ row[0] }}</td>
<td>{{ row[1] }}</td>
<td>{{ row[2] }} ms</td>
</tr>
{% endfor %}
</table>
</div>

</body>
</html>
"""
with app.app_context():
    init_db()
@app.route("/", methods=["GET", "POST"])
def home():
    message = ""

    if request.method == "POST":
        url = request.form.get("url", "").strip()
        result = check_url(url)

        if result:
            status, elapsed = result

            with psycopg.connect(DATABASE_URL) as conn:
                conn.execute(
                    "INSERT INTO link_history (url,status,response_time) VALUES (%s,%s,%s)",
                    (url, str(status), elapsed)
                )

            message = f"HTTP {status} | {elapsed} ms"
        else:
            message = "Unable to check URL safely."

    with psycopg.connect(DATABASE_URL) as conn:
        history = conn.execute("""
            SELECT url,status,response_time
            FROM link_history
            ORDER BY id DESC LIMIT 20
        """).fetchall()

        total = conn.execute(
            "SELECT COUNT(*) FROM link_history"
        ).fetchone()[0]

    return render_template_string(
        HTML, history=history, total=total, message=message
    )

if __name__ == "__main__":
    init_db()
    app.run(host="0.0.0.0", port=8080)
