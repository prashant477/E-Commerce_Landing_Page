# NexaCart Platform

A state-of-the-art e-commerce web application built with Flask, featuring a stunning 2026-era glassmorphism UI, user authentication, live search, and robust order processing.

## 🌟 Key Features

- **Modern 2026 UI/UX**: Custom glassmorphism design, smooth hover micro-interactions, CSS animations (`animate-slide-up`), and global loading overlays.
- **Indian Market Localization**: Fully integrated INR (₹) pricing and locale alignments.
- **Advanced Shopping Cart & Wishlist**: Seamlessly add products, move items between cart and wishlist, and securely checkout.
- **Live Search**: Instant product suggestions powered by Ajax.
- **Order Management**: Users can trace their order history and securely cancel/remove past orders directly from their dashboard.
- **Product Management (Admin)**: A sophisticated admin panel to launch, update, and manage inventory.
- **Dynamic Image Handling**: Auto-scaling product images with beautiful Unsplash fallback placeholders and secure local upload support.

## 🛠 Tech Stack

- **Backend**: Flask (Python web framework), Flask-WTF (CSRF Protection), Flask-Login
- **Database**: SQLite (`ecommerce.db`) with SQLAlchemy ORM
- **Frontend**: HTML5, Vanilla CSS3 (Custom variables), Bootstrap 5, JavaScript (ES6+), Google Fonts (Outfit, Inter)

## 🚀 Getting Started (Installation & Opening)

Follow these exact steps to run NexaCart locally on your machine and open it in your browser.

### 1. Prerequisites
Ensure you have Python 3.8+ installed on your computer.

### 2. Setup the Environment
Open your terminal or command prompt (PowerShell) and navigate to the project directory:
```bash
cd "c:\Users\Prashant Kumar\Desktop\Project 2.0"
```

**(Recommended)** Create and activate a virtual environment:
```bash
python -m venv venv
venv\Scripts\activate  # On Windows
```

### 3. Install Dependencies
Install all the required Python packages from the requirements file:
```bash
pip install -r requirements.txt
```

### 4. Running the Application
Start the Flask development server:
```bash
python app.py
```
*Note: The terminal should output `* Running on http://127.0.0.1:5000`.*

### 5. Open in Browser
Once the server is running, open your favorite web browser (Chrome, Edge, Safari, etc.) and navigate to the following URL:
👉 **[http://127.0.0.1:5000/](http://127.0.0.1:5000/)**

## 🔐 Default Admin Account

To access the Admin Control Panel and manage products, use the following default credentials. Click "Sign In" at the top right, then click "Admin" in the dropdown after logging in.
- **Username**: `admin`
- **Password**: `admin123`

## 🛡 Security Highlights

- **Global CSRF Protection**: All forms (including modals and destructive actions) are rigorously secured with CSRF tokens.
- **Secure Methods**: Destructive actions (like removing items from the cart or deleting products) strictly enforce `POST` methods, eliminating GET-based vulnerabilities.
- **Authentication**: Robust user session management with Flask-Login and password hashing via Werkzeug.