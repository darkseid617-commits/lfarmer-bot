from flask import Flask, request, render_template_string
from urllib.parse import urlparse

app = Flask(__name__)

HTML = """
<h1>LFarmer Bot</h1>
<p>Link Status Checker</p>

<form method="POST">
    <input name="url" placeholder="Enter website URL" required>
    <button type="submit">Check URL</button>
</form>

{% if result %}
<h3>{{ result }}</h3>
{% endif %}
"""

@app.route("/", methods=["GET", "POST"])
def home():
    result = ""

    if request.method == "POST":
        url = request.form.get("url", "").strip()
        parsed = urlparse(url)

        if parsed.scheme in ["http", "https"] and parsed.hostname:
            result = "URL format is valid."
        else:
            result = "Invalid URL."

    return render_template_string(HTML, result=result)

if __name__ == "__main__":
    app.run(host="0.0.0.0", port=8080)￼Enter
