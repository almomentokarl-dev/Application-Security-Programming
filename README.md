# 🔐 Cipher Application - Django Security Project

A comprehensive Django web application implementing three classical encryption/decryption ciphers with user authentication and security features.

## 🎯 Project Overview

This application was developed as part of an Application Security Programming course, demonstrating secure user authentication, input validation, and cryptographic implementations.

## ✨ Features

### 🔐 Authentication System
- **User Registration** with strict validation requirements
- **Secure Login** with attempt limiting (3 attempts before blocking)
- **Session Management** with logout functionality
- **Password Requirements**: 8+ characters with letters, numbers, and special characters

### 🔤 Cipher Implementations
- **Atbash Cipher**: Substitutes each letter with its reverse alphabet position
- **Caesar Cipher**: Shifts letters by a specified number (1-25 positions)
- **Vigenere Cipher**: Uses a keyword for polyalphabetic substitution

### 🛡️ Security Features
- CSRF protection on all forms
- Login attempt tracking and user blocking
- Password strength validation
- Secure session handling
- Input sanitization

## 🚀 Getting Started

### Prerequisites
- Python 3.8+
- Django 5.2.5
- Git

### Installation

1. **Clone the repository**
   ```bash
   git clone https://github.com/almomentokarl-dev/Application-Security-Programming.git
   cd Application-Security-Programming
   ```

2. **Install dependencies**
   ```bash
   pip install django
   ```

3. **Run database migrations**
   ```bash
   python manage.py migrate
   ```

4. **Start the development server**
   ```bash
   python manage.py runserver
   ```

5. **Access the application**
   - Open your browser and go to `http://127.0.0.1:8000/`
   - Register a new account or login with existing credentials

## 📖 Usage Guide

### Registration
1. Navigate to `/register/`
2. Create a username (minimum 6 characters)
3. Set a secure password (8+ chars, letters, numbers, special characters)
4. Confirm your password

### Login
1. Navigate to `/login/`
2. Enter your credentials
3. **Note**: You have 3 attempts before account blocking

### Using Ciphers
1. After successful login, you'll access the cipher interface
2. Enter your text to encrypt/decrypt
3. Select your desired cipher:
   - **Atbash**: Automatic encryption/decryption
   - **Caesar**: Choose shift value (1-25)
   - **Vigenere**: Provide a keyword
4. Choose operation (Encrypt/Decrypt)
5. Click "Process Text" to see results

## 🏗️ Project Structure

```
mysite/
├── manage.py                 # Django management script
├── mysite/                   # Project configuration
│   ├── settings.py          # Django settings
│   ├── urls.py              # Main URL configuration
│   └── wsgi.py              # WSGI configuration
├── cipherapp/               # Main application
│   ├── models.py            # CustomUser model
│   ├── forms.py             # Registration & Login forms
│   ├── views.py             # Application logic
│   ├── utils.py             # Cipher implementations
│   ├── urls.py              # App URL patterns
│   └── templates/           # HTML templates
│       └── cipherapp/
│           ├── register.html
│           ├── login.html
│           └── cipher.html
└── db.sqlite3               # SQLite database
```

## 🔧 Technical Implementation

### Cipher Algorithms

#### Atbash Cipher
- **Method**: Alphabet reversal (A↔Z, B↔Y, etc.)
- **Use Case**: Simple substitution cipher
- **Implementation**: Character mapping with translation tables

#### Caesar Cipher
- **Method**: Fixed shift of alphabet positions
- **Parameters**: Shift value (1-25)
- **Implementation**: Modular arithmetic for character shifting

#### Vigenere Cipher
- **Method**: Keyword-based polyalphabetic substitution
- **Parameters**: Keyword string
- **Implementation**: Repeating key pattern for variable shifts

### Security Measures
- **Input Validation**: Regex patterns for username/password
- **CSRF Protection**: Django's built-in CSRF middleware
- **Authentication**: Custom user model with login tracking
- **Session Security**: Secure session configuration

## 🎓 Educational Objectives

This project demonstrates:
- Secure web application development
- User authentication and authorization
- Input validation and sanitization
- Classical cryptography implementation
- Django framework best practices
- Git version control

## 📝 Requirements Fulfilled

✅ **Registration Module**: 6+ character username, 8+ character password with complexity  
✅ **Login Module**: 3-attempt limit with user blocking  
✅ **Atbash Cipher**: Complete implementation with encrypt/decrypt  
✅ **Caesar Cipher**: Configurable shift with encrypt/decrypt  
✅ **Vigenere Cipher**: Keyword-based with encrypt/decrypt  
✅ **Professional UI**: Responsive design with user feedback  
✅ **Security Features**: CSRF protection, input validation, session management  

## 🤝 Contributing

This is an educational project. Feel free to fork and experiment with additional features or security enhancements.

## 📄 License

This project is for educational purposes as part of Application Security Programming coursework.

## 👨‍💻 Author

**almomentokarl-dev**  
Application Security Programming Student

---

*Built with Django 5.2.5 | Python 3.13 | SQLite*