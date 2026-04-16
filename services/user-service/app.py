from flask import Flask, request, jsonify
from flask_cors import CORS

app = Flask(__name__)
CORS(app)

users = []

@app.route('/register', methods=['POST'])
def register():
    data = request.json
    users.append(data)
    return jsonify({"msg": "user registered", "data": data})

@app.route('/login', methods=['POST'])
def login():
    return jsonify({"msg": "login success"})

if __name__ == '__main__':
    app.run(host='0.0.0.0', port=5001)