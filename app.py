from flask import Flask, request, render_template_string

app = Flask(__name__)

HTML = """
<!DOCTYPE html>
<html>
<head>
    <title>Even Odd Checker</title>
</head>
<body>
    <h2>Even or Odd Checker</h2>
    <form method="POST">
        <input type="number" name="number" required>
        <button type="submit">Check</button>
    </form>
    {% if result %}
        <h3>{{ result }}</h3>
    {% endif %}
</body>
</html>
"""

@app.route("/", methods=["GET", "POST"])
def home():
    result = ""
    if request.method == "POST":
        number = int(request.form["number"])
        if number % 2 == 0:
            result = "Even Number"
        else:
            result = "Odd Number"
    return render_template_string(HTML, result=result)

if __name__ == "__main__":
    app.run(debug=True)
