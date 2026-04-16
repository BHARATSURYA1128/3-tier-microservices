from flask import Flask, request, jsonify
from flask_cors import CORS

app = Flask(__name__)
CORS(app)

posts = []

@app.route('/create-post', methods=['POST'])
def create_post():
    data = request.json
    posts.append(data)
    return jsonify({"msg": "post created", "data": data})

@app.route('/get-posts', methods=['GET'])
def get_posts():
    return jsonify(posts)

if __name__ == '__main__':
    app.run(host='0.0.0.0', port=5002)