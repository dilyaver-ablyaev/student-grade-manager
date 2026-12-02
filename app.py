from flask import Flask, render_template_string, request, redirect

app = Flask(__name__)

students = []

@app.route('/')
def index():
    average_grade = average_grade()
    highest_grade = highest_grade()
    count_students = count_students()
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
            <h2>Average Grade: {{ average_grade }}</h2>
            <h2>Highest Grade: {{ highest_grade['name']}}, {{ highest_grade['grade'] }}</h2>
            <h2>Total Students: {{ count_students }}</h2>
        </body>
        </html>
    ''', students=students, average_grade=average_grade, highest_grade=highest_grade, count_students=count_students)

@app.route('/', methods=['POST'])
def add_student():
    name = request.form['name']
    grade = int(request.form['grade'])
    students.append({'name': name, 'grade': grade})
    return redirect('/')

def average_grade():
    if not students:
        return 0
    total_grade = sum(student['grade'] for student in students)
    average_grade = total_grade / len(students)
    return average_grade

def highest_grade():
    if not students:
        return None
    highest_grade = max(student['grade'] for student in students)
    return {'name': max(students, key=lambda x: x['grade'])['name'], 'grade': highest_grade}

def count_students():
    return len(students)

if __name__ == '__main__':
    app.run(host='0.0.0.0', port=5000)
