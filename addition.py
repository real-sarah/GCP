from flask import Flask, request

app = Flask(__name__)

@app.route("/")
def home():
    return """
    <h2>Add Two Numbers</h2>
    <form action="/add" method="post">
        <input type="number" name="num1" placeholder="Enter first number" required><br><br>
        <input type="number" name="num2" placeholder="Enter second number" required><br><br>
        <button type="submit">Add</button>
    </form>
    """

@app.route("/add", methods=["POST"])
def add():
    num1 = float(request.form["num1"])
    num2 = float(request.form["num2"])
    result = num1 + num2

    return f"<h2>Result: {result}</h2><br><a href='/'>Go back</a>"

if __name__ == "__main__":
    app.run(host="0.0.0.0", port=80)