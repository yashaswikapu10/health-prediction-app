from flask import Flask, render_template, request, redirect
import sqlite3

app = Flask(__name__)

# AI Prediction Function
def predict_health(glucose, haemoglobin, cholesterol):

    glucose = float(glucose)
    haemoglobin = float(haemoglobin)
    cholesterol = float(cholesterol)

    if glucose > 140 and cholesterol > 240:
        return "High Risk of Diabetes and Heart Disease"

    elif glucose > 140:
        return "Possible Diabetes Risk"

    elif haemoglobin < 12:
        return "Possible Anemia Risk"

    elif cholesterol > 240:
        return "Possible Heart Disease Risk"

    else:
        return "Healthy"


# Home Page
@app.route('/')
def home():

    conn = sqlite3.connect('database.db')

    patients = conn.execute(
        "SELECT * FROM patients"
    ).fetchall()

    conn.close()

    return render_template(
        'index.html',
        patients=patients
    )


# Add Patient
@app.route('/add', methods=['GET', 'POST'])
def add():

    if request.method == 'POST':

        full_name = request.form['full_name']
        email = request.form['email']
        dob = request.form['dob']
        glucose = request.form['glucose']
        haemoglobin = request.form['haemoglobin']
        cholesterol = request.form['cholesterol']

        remarks = predict_health(
            glucose,
            haemoglobin,
            cholesterol
        )

        conn = sqlite3.connect('database.db')

        conn.execute("""
        INSERT INTO patients
        (
        full_name,
        dob,
        email,
        glucose,
        haemoglobin,
        cholesterol,
        remarks
        )
        VALUES (?, ?, ?, ?, ?, ?, ?)
        """,
        (
        full_name,
        dob,
        email,
        glucose,
        haemoglobin,
        cholesterol,
        remarks
        ))

        conn.commit()
        conn.close()

        return redirect('/')

    return render_template('add.html')


# Edit Patient
@app.route('/edit/<int:id>', methods=['GET', 'POST'])
def edit(id):

    conn = sqlite3.connect('database.db')

    if request.method == 'POST':

        full_name = request.form['full_name']
        email = request.form['email']
        dob = request.form['dob']
        glucose = request.form['glucose']
        haemoglobin = request.form['haemoglobin']
        cholesterol = request.form['cholesterol']

        remarks = predict_health(
            glucose,
            haemoglobin,
            cholesterol
        )

        conn.execute("""
        UPDATE patients
        SET
        full_name=?,
        dob=?,
        email=?,
        glucose=?,
        haemoglobin=?,
        cholesterol=?,
        remarks=?
        WHERE id=?
        """,
        (
        full_name,
        dob,
        email,
        glucose,
        haemoglobin,
        cholesterol,
        remarks,
        id
        ))

        conn.commit()
        conn.close()

        return redirect('/')

    patient = conn.execute(
        "SELECT * FROM patients WHERE id=?",
        (id,)
    ).fetchone()

    conn.close()

    return render_template(
        'edit.html',
        patient=patient
    )


# Delete Patient
@app.route('/delete/<int:id>')
def delete(id):

    conn = sqlite3.connect('database.db')

    conn.execute(
        "DELETE FROM patients WHERE id=?",
        (id,)
    )

    conn.commit()
    conn.close()

    return redirect('/')


if __name__ == '__main__':
    app.run(debug=True)