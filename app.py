from flask import Flask, request, render_template_string, redirect
import sqlite3

app = Flask(__name__)   # ← خاص هادي تكون قبل @app.route

# ===== إنشاء قاعدة البيانات =====
def init_db():
    conn = sqlite3.connect('database.db')
    c = conn.cursor()
    c.execute('''
        CREATE TABLE IF NOT EXISTS etudiants (
            id TEXT PRIMARY KEY,
            nom TEXT,
            filiere TEXT,
            date TIMESTAMP DEFAULT CURRENT_TIMESTAMP
        )
    ''')
    conn.commit()
    conn.close()

init_db()

# ===== ROUTE REGISTER =====
@app.route('/register')
def register():

    id = request.args.get('id')
    nom = request.args.get('nom')
    filiere = request.args.get('filiere')

    if not id or not nom or not filiere:
        return "ERROR_DATA"

    conn = sqlite3.connect('database.db')
    c = conn.cursor()

    c.execute("SELECT * FROM etudiants WHERE id=?", (id,))
    if c.fetchone():
        conn.close()
        return "DEJA_INSCRIT"

    c.execute(
        "INSERT INTO etudiants (id, nom, filiere) VALUES (?, ?, ?)",
        (id, nom, filiere)
    )

    conn.commit()
    conn.close()

    return "INSCRIPTION_OK"

# ===== الصفحة الرئيسية =====
@app.route('/')
def index():
    conn = sqlite3.connect('database.db')
    c = conn.cursor()
    c.execute("SELECT * FROM etudiants")
    data = c.fetchall()
    conn.close()

    return render_template_string("""
    <h2>Liste des Etudiants</h2>
    <table border="1" cellpadding="10">
        <tr>
            <th>ID</th>
            <th>Nom</th>
            <th>Filiere</th>
            <th>Date</th>
        </tr>
        {% for row in data %}
        <tr>
            <td>{{row[0]}}</td>
            <td>{{row[1]}}</td>
            <td>{{row[2]}}</td>
            <td>{{row[3]}}</td>
        </tr>
        {% endfor %}
    </table>
    """, data=data)

if __name__ == '__main__':
    app.run()