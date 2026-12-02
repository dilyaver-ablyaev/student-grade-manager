from flask import Flask, redirect, render_template_string, request

app = Flask(__name__)

students = []
next_id = 1


def average_grade():
    if not students:
        return 0
    return sum(s["grade"] for s in students) / len(students)


def highest_grade():
    if not students:
        return None
    return max(students, key=lambda s: s["grade"])


def count_students():
    return len(students)


@app.route("/")
def index(error=None):
    return render_template_string(
        """
        <!DOCTYPE html>
        <html lang="en">
        <head>
            <meta charset="UTF-8">
            <title>Student Grade Manager</title>
        </head>
        <body>
            <h1>Student Grade Manager</h1>

            {% if error %}
                <p style="color: red;">{{ error }}</p>
            {% endif %}

            <form method="POST" action="/">
                <label for="name">Name:</label>
                <input type="text" id="name" name="name">
                <br><br>

                <label for="grade">Grade:</label>
                <input type="number" id="grade" name="grade">
                <br><br>

                <button type="submit">Add Student</button>
            </form>

            <h2>Statistics</h2>

            <p>Average grade: {{ "%.2f"|format(average) }}</p>
            <p>Total students: {{ count }}</p>

            {% if highest %}
                <p>
                    Best student: {{ highest['name'] }}
                    ({{ highest['grade'] }})
                </p>
            {% else %}
                <p>Best student: N/A</p>
            {% endif %}

            <h2>Student Records</h2>

            <table border="1" cellpadding="8">
                <tr>
                    <th>ID</th>
                    <th>Name</th>
                    <th>Grade</th>
                    <th>Action</th>
                </tr>

                {% for student in students %}
                <tr>
                    <td>{{ student['id'] }}</td>
                    <td>{{ student['name'] }}</td>
                    <td>{{ student['grade'] }}</td>
                    <td>
                        <form method="POST"
                              action="/delete/{{ student['id'] }}">
                            <button type="submit">Delete</button>
                        </form>
                    </td>
                </tr>
                {% endfor %}
            </table>

            {% if not students %}
                <p>No students registered.</p>
            {% endif %}
        </body>
        </html>
        """,
        students=students,
        average=average_grade(),
        highest=highest_grade(),
        count=count_students(),
        error=error,
    )


@app.route("/", methods=["POST"])
def add_student():
    global next_id

    name = request.form.get("name", "").strip()
    grade_input = request.form.get("grade", "")

    if not name:
        return index(error="Student name cannot be empty."), 400

    try:
        grade = int(grade_input)
    except ValueError:
        return index(error="Grade must be an integer."), 400

    if not 0 <= grade <= 100:
        return index(error="Grade must be between 0 and 100."), 400

    students.append(
        {
            "id": next_id,
            "name": name,
            "grade": grade,
        }
    )

    next_id += 1

    return redirect("/")


@app.route("/delete/<int:student_id>", methods=["POST"])
def delete_student(student_id):
    for student in students:
        if student["id"] == student_id:
            students.remove(student)
            return redirect("/")

    return index(error="Student not found."), 404


if __name__ == "__main__":
    app.run(host="0.0.0.0", port=5000)
