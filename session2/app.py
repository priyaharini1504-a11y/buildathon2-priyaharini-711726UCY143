from flask import Flask, render_template, request, redirect

app = Flask(__name__)
messages = []

@app.route("/")
def home():
    return render_template("index.html", messages=messages)

@app.route("/sign", methods=["POST"])
def sign():
    name = request.form.get("name", "").strip()
    message = request.form.get("message", "").strip()
    if name and message:
        messages.append({"name": name, "message": message})
    return redirect("/")

if __name__ == "__main__":
    app.run(debug=True, port=8000)