from flask import Flask, request, jsonify
import uuid

app = Flask(__name__)

# In-memory database
users = []

# CREATE USER
@app.route('/users', methods=['POST'])
def create_user():
    data = request.get_json()

    name = data.get('name')
    email = data.get('email')
    age = data.get('age')

    if not name or not email or not age:
        return jsonify({"message": "All fields required"}), 400

    if '@' not in email:
        return jsonify({"message": "Invalid email"}), 400

    new_user = {
        "id": str(uuid.uuid4()),
        "name": name,
        "email": email,
        "age": age
    }

    users.append(new_user)
    return jsonify(new_user), 201


# GET ALL USERS
@app.route('/users', methods=['GET'])
def get_users():
    return jsonify(users)


# GET ONE USER
@app.route('/users/<id>', methods=['GET'])
def get_user(id):
    user = next((u for u in users if u["id"] == id), None)

    if not user:
        return jsonify({"message": "User not found"}), 404

    return jsonify(user)


# UPDATE USER
@app.route('/users/<id>', methods=['PUT'])
def update_user(id):
    data = request.get_json()
    user = next((u for u in users if u["id"] == id), None)

    if not user:
        return jsonify({"message": "User not found"}), 404

    if 'email' in data and '@' not in data['email']:
        return jsonify({"message": "Invalid email"}), 400

    user['name'] = data.get('name', user['name'])
    user['email'] = data.get('email', user['email'])
    user['age'] = data.get('age', user['age'])

    return jsonify(user)


# DELETE USER
@app.route('/users/<id>', methods=['DELETE'])
def delete_user(id):
    global users
    users = [u for u in users if u["id"] != id]

    return jsonify({"message": "User deleted"})


if __name__ == '__main__':
    app.run(debug=True)