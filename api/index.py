from flask import Flask, render_template, request, redirect

app = Flask(__name__, template_folder='../templates', static_folder='../static')
students = []

@app.route("/", methods=["GET", "POST"])
def index():
    if request.method == "POST":
        student = {
            "name": request.form["name"],
            "course": request.form["course"],
            "age": request.form["age"]
        }
        students.append(student)
        return redirect("/")
    return render_template("index.html", students=students)

@app.route("/edit/<int:id>", methods=["GET", "POST"])
def edit(id):
    if request.method == "POST":
        students[id]["name"] = request.form["name"]
        students[id]["course"] = request.form["course"]
        students[id]["age"] = request.form["age"]
        return redirect("/")
    student = students[id]
    return render_template("index.html", students=students, edit_id=id, edit_student=student)

@app.route("/delete/<int:id>")
def delete(id):
    students.pop(id)
    return redirect("/")

if __name__ == "__main__":
    app.run(debug=True)
