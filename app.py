from flask import Flask, render_template_string, request, redirect

app = Flask(__name__)

students = []

@app.route('/')
def index():
    return render_template_string('''
        <!DOCTYPE html>
        <html>
        <head>
            <title>Student Records</title>
        </head>
        <body>
            <h1>Student Records</h1>
            <form method="post">
                <label for="name">Name:</label>
                <input type="text" id="name" name="name"><br><br>
                <label for="grade">Grade:</label>
                <input type="number" id="grade" name="grade"><br><br>
                <input type="submit" value="Add Student">
            </form>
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
    ''', students=students)

@app.route('/', methods=['POST'])
def add_student():
    name = request.form['name']
    grade = int(request.form['grade'])
    students.append({'name': name, 'grade': grade})
    return redirect('/')

@app.route('/average-grade')
def average_grade():
    if not students:
        return "No students registered."
    total_grade = sum(student['grade'] for student in students)
    average_grade = total_grade / len(students)
    return f"Average Grade: {average_grade:.2f}"

@app.route('/highest-grade')
def highest_grade():
    if not students:
        return "No students registered."
    highest_grade = max(student['grade'] for student in students)
    return f"Highest Grade: {highest_grade}"

@app.route('/count-students')
def count_students():
    return f"Number of Students: {len(students)}"

if __name__ == '__main__':
    app.run(host='0.0.0.0', port=5000)
