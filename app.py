from flask import Flask, redirect, render_template_string, request

app = Flask(__name__)

students = []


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
def index():
    average = average_grade()
    highest = highest_grade()
    count = count_students()

    return render_template_string("""
        <!DOCTYPE html>
        <html>
        <head>
            <title>Student Grade Manager</title>
        </head>
        <body>
            <h1>Student Grade Manager</h1>

            <form method="post">
                <label for="name">Name:</label>
                <input type="text" id="name" name="name">
                <br><br>

                <label for="grade">Grade:</label>
                <input type="number" id="grade" name="grade">
                <br><br>

                <input type="submit" value="Add Student">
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

            <table border="1">
                <tr>
                    <th>Name</th>
                    <th>Grade</th>
                </tr>

                {% for student in students %}
                <tr>
                    <td>{{ student['name'] }}</td>
                    <td>{{ student['grade'] }}</td>
                </tr>
                {% endfor %}
            </table>
        </body>
        </html>
    """,
        students=students,
        average=average,
        highest=highest,
        count=count
    )


@app.route("/", methods=["POST"])
def add_student():
    name = request.form["name"]
    grade = request.form["grade"]

    try:
        grade = int(grade)
        if not name or not isinstance(grade, int) or grade < 0 or grade > 100:
            return render_template_string("""
                <!DOCTYPE html>
                <html>
                <head>
                    <title>Student Grade Manager</title>
                </head>
                <body>
                    <h1>Student Grade Manager</h1>

                    <p>Invalid input. Please enter a valid name and grade between 0 and 100.</p>
                </body>
                </html>
            """)
    except ValueError:
        return render_template_string("""
            <!DOCTYPE html>
            <html>
            <head>
                <title>Student Grade Manager</title>
            </head>
            <body>
                <h1>Student Grade Manager</h1>

                <p>Invalid input. Please enter a valid name and grade between 0 and 100.</p>
            </body>
            </html>
        """)

    students.append({
        "name": name,
        "grade": grade
    })

    return redirect("/")


if __name__ == "__main__":
    app.run(host="0.0.0.0", port=5000)
