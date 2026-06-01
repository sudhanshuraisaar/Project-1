from flask import Flask, request, jsonify
import sqlite3

app = Flask(__name__)

DATABASE = "database.db"


# =========================
# DATABASE CONNECTION
# =========================
def get_db_connection():
    conn = sqlite3.connect(DATABASE)
    conn.row_factory = sqlite3.Row
    return conn


# =========================
# CREATE TABLE
# =========================
def create_table():
    conn = get_db_connection()

    conn.execute("""
        CREATE TABLE IF NOT EXISTS users (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            name TEXT NOT NULL,
            email TEXT NOT NULL,
            age INTEGER
        )
    """)

    conn.commit()
    conn.close()


create_table()


# =========================
# INSERT DATA
# =========================
@app.route('/add_user', methods=['POST'])
def add_user():

    data = request.get_json()

    name = data['name']
    email = data['email']
    age = data['age']

    conn = get_db_connection()

    conn.execute(
        "INSERT INTO users (name, email, age) VALUES (?, ?, ?)",
        (name, email, age)
    )

    conn.commit()
    conn.close()

    return jsonify({
        "message": "User added successfully"
    })


# =========================
# GET ALL DATA
# =========================
@app.route('/get_users', methods=['GET'])
def get_users():

    conn = get_db_connection()

    users = conn.execute(
        "SELECT * FROM users"
    ).fetchall()

    conn.close()

    user_list = []

    for user in users:
        user_list.append({
            "id": user["id"],
            "name": user["name"],
            "email": user["email"],
            "age": user["age"]
        })

    return jsonify(user_list)


# =========================
# GET SINGLE DATA
# =========================
@app.route('/get_user/<int:id>', methods=['GET'])
def get_user(id):

    conn = get_db_connection()

    user = conn.execute(
        "SELECT * FROM users WHERE id = ?",
        (id,)
    ).fetchone()

    conn.close()

    if user is None:
        return jsonify({
            "message": "User not found"
        }), 404

    return jsonify({
        "id": user["id"],
        "name": user["name"],
        "email": user["email"],
        "age": user["age"]
    })


# =========================
# UPDATE DATA
# =========================
@app.route('/update_user/<int:id>', methods=['PUT'])
def update_user(id):

    data = request.get_json()

    name = data['name']
    email = data['email']
    age = data['age']

    conn = get_db_connection()

    conn.execute("""
        UPDATE users
        SET name = ?, email = ?, age = ?
        WHERE id = ?
    """, (name, email, age, id))

    conn.commit()
    conn.close()

    return jsonify({
        "message": "User updated successfully"
    })


# =========================
# DELETE DATA
# =========================
@app.route('/delete_user/<int:id>', methods=['DELETE'])
def delete_user(id):

    conn = get_db_connection()

    conn.execute(
        "DELETE FROM users WHERE id = ?",
        (id,)
    )

    conn.commit()
    conn.close()

    return jsonify({
        "message": "User deleted successfully"
    })


# =========================
# MAIN
# =========================
if __name__ == '__main__':
    app.run(debug=True)