from flask import Flask, render_template, request, redirect, url_for

app = Flask(__name__)

students = []

@app.route("/", methods=["GET", "POST"])
def index():
    if request.method == "POST":
        name = request.form["name"]
        course = request.form["course"]
        age = request.form["age"]

        students.append({
            "name": name,
            "course": course,
            "age": age
        })
        return redirect(url_for("index"))

    return render_template("index.html", students=students)

@app.route("/delete/<int:id>")
def delete(id):
    if id < len(students):
        students.pop(id)
    return redirect(url_for("index"))

@app.route("/edit/<int:id>", methods=["GET", "POST"])
def edit(id):
    if request.method == "POST":
        students[id]["name"] = request.form["name"]
        students[id]["course"] = request.form["course"]
        students[id]["age"] = request.form["age"]
        return redirect(url_for("index"))

    return render_template("edit.html", student=students[id], id=id)

if __name__ == "__main__":
    app.run(debug=True)
