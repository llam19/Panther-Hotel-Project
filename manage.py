from flask import Flask, render_template, request, redirect, url_for
import sqlite3
import os

app = Flask(__name__)
app.config['DATABASE'] = os.path.join('instance', 'hotel.db')

def get_db():
    conn = sqlite3.connect(app.config['DATABASE'])
    conn.row_factory = sqlite3.Row
    return conn

def init_db():
    conn = get_db()
    conn.execute('''
        CREATE TABLE IF NOT EXISTS reservations (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            name TEXT,
            checkin TEXT,
            checkout TEXT,
            room_type TEXT
        )
    ''')
    conn.commit()
    conn.close()

if not os.path.exists('instance'):
    os.makedirs('instance')

init_db()

@app.route('/')
def home():
    return render_template('welcome.html')

@app.route('/reservation', methods=['GET', 'POST'])
def reservation():
    if request.method == 'POST':
        name = request.form['name']
        checkin = request.form['checkin']
        checkout = request.form['checkout']
        room_type = request.form['room_type']

        conn = get_db()
        conn.execute(
            'INSERT INTO reservations (name, checkin, checkout, room_type) VALUES (?, ?, ?, ?)',
            (name, checkin, checkout, room_type)
        )
        conn.commit()
        conn.close()

        return redirect(url_for(
            'confirmation',
            name=name,
            checkin=checkin,
            checkout=checkout,
            room_type=room_type
        ))

    return render_template('reservation.html')

@app.route('/confirmation')
def confirmation():
    name = request.args.get('name')
    checkin = request.args.get('checkin')
    checkout = request.args.get('checkout')
    room_type = request.args.get('room_type')

    return render_template(
        'confirmation.html',
        name=name,
        checkin=checkin,
        checkout=checkout,
        room_type=room_type
    )

@app.route('/reservations')
def reservations():
    conn = get_db()
    data = conn.execute('SELECT * FROM reservations').fetchall()
    conn.close()
    return render_template('reservations.html', reservations=data)

if __name__ == '__main__':
    app.run(debug=True)
