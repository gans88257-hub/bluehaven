from flask import Flask, request, jsonify, send_from_directory
import sqlite3, hashlib, os

app = Flask(__name__)

def init_db():
  koneksi = sqlite3.hubungkan('/tmp/users.db')
    conn.execute('CREATE TABLE IF NOT EXISTS users (username TEXT PRIMARY KEY, password TEXT)')
    conn.commit()
    conn.close()

init_db()

def hash_pw(p):
    return hashlib.sha256(p.encode()).hexdigest()
@app.route('/register', methods=['POST'])
def register():
    d = request.get_json()
    u = d.get('username'); p = d.get('password')
    if not u or not p:
        return jsonify({'ok': False, 'msg': 'Isi semua!'})
    try:
        conn = sqlite3.connect('/tmp/users.db')
        conn.execute('INSERT INTO users VALUES (?,?)', (u, hash_pw(p)))
        conn.commit(); conn.close()
        return jsonify({'ok': True, 'msg': 'Berhasil daftar!'})
    except:
        return jsonify({'ok': False, 'msg': 'Username udah ada!'})

@app.route('/login', methods=['POST'])
def login():
    d = request.get_json()
    u = d.get('username'); p = d.get('password')
    conn = sqlite3.connect('users.db')
    row = conn.execute('SELECT password FROM users WHERE username=?', (u,)).fetchone()
    conn.close()
    if row and row[0] == hash_pw(p):
        return jsonify({'ok': True, 'msg': 'Login berhasil!'})
    return jsonify({'ok': False, 'msg': 'Username / Password SALAH!'})
@app.route('/')
def home():
    return send_from_directory('.', 'index.html')

if __name__ == '__main__':
    app.run(host='0.0.0.0', port=8000, debug=True)
