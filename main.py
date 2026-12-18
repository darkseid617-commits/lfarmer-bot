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
