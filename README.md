# StayEase – Online Hotel Booking & Reservation System

StayEase is a complete full-stack web application designed for real-time hotel room booking and reservations. This project features a clean, responsive, modern, and professional user interface.

## 🚀 Features

- **User Authentication**: Secure registration and login functionalities with password hashing.
- **Room Browsing**: View available rooms with descriptions, prices, and high-quality placeholder images.
- **Booking System**: Select check-in/out dates and complete the booking securely.
- **User Dashboard**: A dedicated dashboard for users to view and manage their bookings.
- **Admin Dashboard**: Manage rooms (add, delete) and view all bookings across the platform.
- **Modern UI/UX**: Designed with a sleek Dark Blue, White, and Gold color palette, responsive layout, and smooth animations.

## 🛠️ Technology Stack

- **Frontend**: HTML5, CSS3 (Custom Styles), JavaScript, FontAwesome
- **Backend**: Python Flask
- **Database**: MySQL
- **Libraries/Tools**: `mysql-connector-python`, `Werkzeug`

## 📂 Project Structure

```
project/
│
├── static/
│   ├── css/style.css
│   ├── js/script.js
│   └── images/ (hero and room placeholders)
│
├── templates/
│   ├── base.html
│   ├── index.html
│   ├── login.html
│   ├── register.html
│   ├── rooms.html
│   ├── booking.html
│   ├── dashboard.html
│   └── admin.html
│
├── app.py
├── database.sql
├── init_db.py
├── requirements.txt
└── README.md
```

## ⚙️ Setup Instructions

1. **Clone the Repository** (or download the source).
2. **Setup Virtual Environment** (optional but recommended):
   ```bash
   python -m venv venv
   source venv/bin/activate # On Windows: venv\Scripts\activate
   ```
3. **Install Dependencies**:
   ```bash
   pip install -r requirements.txt
   ```
4. **Database Setup**:
   Ensure MySQL is running locally. The database credentials in `app.py` and `init_db.py` are set to `root` / `mohanraj@292005`. 
   Run the initialization script to automatically create the database and tables:
   ```bash
   python init_db.py
   python update_db.py
   ```
5. **Run the Application**:
   ```bash
   python app.py
   ```
6. **Access**:
   Open `http://127.0.0.from:5000` in your web browser. 
   Admin credentials: `admin@stayease.com` / `admin123`.

## 📸 Future Improvements

- Integrate an online payment gateway (Stripe/PayPal).
- Add email notifications for booking confirmations.
- Implement more robust date-range availability checks.
- Add user profile management (avatar, update details).

---
*Developed by Mohan Raj*
