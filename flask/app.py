from flask import Flask, render_template, request
import mysql.connector
app = Flask(__name__)
conn = mysql.connector.connect(
    host="127.0.0.1",
    port=3306,
    user="root",
    password="mysql123",
    database="workshop_db",
)
cursor = conn.cursor()
@app.route('/')
def home():
    return 'Welcome to the Home Page'
@app.route('/about')
def about():
    return 'This is the about page'
@app.route('/hello/<name>')
def greet(name):
    return f'Hello, {name}! Welcome to Flask!'
@app.route('/contact', methods=['GET','POST'])
def contact():
    if request.method == 'POST':

        name = request.form['name']
        email = request.form['email']
        mesage = request.form['mesage']

        query = """
        INSERT INTO contacts
        (name, email, mesage)
        VALUES (%s, %s, %s)
        """

        cursor.execute(
            query,
            (name, email, mesage)
        )
        conn.commit()
        return f"Thanks {name}! Data saved successfully."
    return render_template('contact.html')
if __name__ == '__main__':
    app.run(debug=True)