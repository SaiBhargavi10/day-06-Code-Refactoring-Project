from flask import Flask, render_template, request, session
from logic.calculator import process_input

app = Flask(__name__)
app.secret_key = "refactoring-project-secret"


@app.route("/", methods=["GET", "POST"])
def index():
    result = None
    error = None

    if "history" not in session:
        session["history"] = []

    if request.method == "POST":
        user_input = request.form.get("numbers", "").strip()

        if not user_input:
            error = "Please enter at least one number."
        else:
            result = process_input(user_input)

            session["history"].insert(0, {
                "input": user_input,
                "average": result["stats"]["average"]
            })

            session["history"] = session["history"][:5]

    return render_template(
        "index.html",
        result=result,
        error=error,
        history=session["history"]
    )


if __name__ == "__main__":
    app.run(debug=True)
