# 🧑‍💻 User CRUD REST API

---

## 📌 Project Description

This project is a simple REST API built using Python and Flask.
It performs CRUD (Create, Read, Update, Delete) operations on user data.
The API includes input validation and returns appropriate HTTP status codes.

---

## 🚀 Technologies Used

* Python
* Flask
* Postman (for API testing)

---

## 📁 Project Structure

```
user-crud-api/
│
├── app.py
├── README.md
└── screenshots/
    ├── create_user.png
    ├── get_all_users.png
    ├── get_one_user.png
    ├── update_user.png
    ├── delete_user.png
    ├── 400_error.png
    └── 404_error.png
```

---

## ▶️ How to Run the Project

1. Install Flask:

```
pip install flask
```

2. Run the application:

```
python app.py
```

3. Server will start at:

```
http://127.0.0.1:5000/
```

---

## 📡 API Endpoints

### 🔹 1. Create User

* **Method:** POST
* **URL:** `/users`

**Request Body:**

```json
{
  "name": "Alice",
  "email": "alice@gmail.com",
  "age": 22
}
```

**Response:** 201 Created

📸 Screenshot:
![Create User](screenshots/create_user.png)

---

### 🔹 2. Get All Users

* **Method:** GET
* **URL:** `/users`

**Response:** 200 OK

📸 Screenshot:
![Get All Users](screenshots/get_all_users.png)

---

### 🔹 3. Get Single User

* **Method:** GET
* **URL:** `/users/{id}`

**Response:** 200 OK / 404 Not Found

📸 Screenshot:
![Get One User](screenshots/get_one_user.png)

---

### 🔹 4. Update User

* **Method:** PUT
* **URL:** `/users/{id}`

**Request Body:**

```json
{
  "name": "Alice Updated",
  "age": 25
}
```

**Response:** 200 OK

📸 Screenshot:
![Update User](screenshots/update_user.png)

---

### 🔹 5. Delete User

* **Method:** DELETE
* **URL:** `/users/{id}`

**Response:** 200 OK

📸 Screenshot:
![Delete User](screenshots/delete_user.png)

---

## ⚠️ Error Handling

### 🔸 400 Bad Request

Occurs when:

* Required fields are missing
* Email format is invalid

**Example Response:**

```json
{
  "message": "Invalid email"
}
```

📸 Screenshot:
![400 Error](screenshots/400_error.png)

---

### 🔸 404 Not Found

Occurs when:

* User does not exist

**Example Response:**

```json
{
  "message": "User not found"
}
```

📸 Screenshot:
![404 Error](screenshots/404_error.png)

---

## 🧪 Testing

All API endpoints were tested using Postman.

---

## 🎯 Features

* Create, Read, Update, Delete operations
* Input validation
* Proper HTTP status codes (200, 201, 400, 404)
* In-memory data storage

---

## 📌 Conclusion

This project demonstrates a basic REST API implementation using Flask with full CRUD functionality, validation, and error handling.

---

## 👤 Author
Ekshithaa Devi BS