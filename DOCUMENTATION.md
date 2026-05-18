# StayEase - Project Documentation

## 1. Introduction
"StayEase" is a comprehensive online hotel booking and reservation system designed to simplify the process of finding and booking hotel rooms for customers, while also providing hotel administrators with an efficient way to manage rooms and reservations. The application provides a seamless experience, allowing users to browse rooms, check availability, and make bookings in real-time.

## 2. Objective
The primary objective of this project is to develop a fully functional, responsive, and robust web application that demonstrates full-stack development skills. It aims to bridge the gap between hotel management and guests by providing a centralized platform for secure user authentication, real-time room availability tracking, and booking management.

## 3. Modules
The system is divided into two primary modules:

### 3.1 User Module
- **Registration/Login**: Secure user authentication.
- **Room Browsing**: Viewing a catalog of available rooms with details and prices.
- **Booking Management**: Selecting dates, making a reservation, and viewing booking history in a dedicated dashboard.
- **Cancellation**: Ability to cancel a booked room.

### 3.2 Admin Module
- **Dashboard**: A centralized view of the hotel's operations.
- **Room Management**: Ability to add new rooms to the system or delete existing ones.
- **Booking Oversight**: View all bookings made by all users across the platform.
- **User Management**: View registered users and delete accounts if necessary.

## 4. System Architecture
The application follows a traditional **Client-Server Architecture** using the MVC (Model-View-Controller) design pattern logic implicitly managed by Flask:
- **Client (Frontend)**: Developed using HTML5, CSS3, and JavaScript. It communicates with the backend via HTTP GET/POST requests.
- **Server (Backend)**: Built with Python Flask. It processes user requests, handles session management, business logic (booking validation, authentication), and connects to the database.
- **Database**: MySQL serves as the relational database to persistently store user data, room details, and booking records.

## 5. Database Design
The database `hotel_booking_system` consists of three interconnected tables:

- **`users` Table**:
  - `id` (INT, Primary Key)
  - `fullname` (VARCHAR)
  - `email` (VARCHAR, Unique)
  - `password` (VARCHAR, Hashed)
  - `role` (VARCHAR, 'admin' or 'user')

- **`rooms` Table**:
  - `id` (INT, Primary Key)
  - `room_name` (VARCHAR)
  - `price` (DECIMAL)
  - `description` (TEXT)
  - `image` (VARCHAR)
  - `availability` (BOOLEAN)

- **`bookings` Table**:
  - `id` (INT, Primary Key)
  - `user_id` (INT, Foreign Key referencing `users(id)`)
  - `room_id` (INT, Foreign Key referencing `rooms(id)`)
  - `check_in` (DATE)
  - `check_out` (DATE)
  - `guests` (INT)
  - `status` (VARCHAR)

## 6. Technologies Used
- **Frontend**: HTML5, CSS3 (Vanilla), JavaScript, FontAwesome (for icons).
- **Backend Framework**: Python Flask.
- **Database**: MySQL.
- **Database Connector**: `mysql-connector-python`.
- **Security**: `Werkzeug.security` (for password hashing).

## 7. Workflow
1. **Visitor Flow**: A visitor lands on the homepage, browses the hotel amenities and featured rooms.
2. **Registration/Login**: To book a room, the visitor registers an account and logs in, establishing a secure session.
3. **Booking Flow**: The user browses available rooms on the "Rooms" page, clicks "Book Now", selects check-in/check-out dates, and confirms the booking.
4. **Dashboard**: The user is redirected to their dashboard where they can see the 'Confirmed' booking.
5. **Admin Flow**: An administrator logs in with admin credentials, views all system activities, adds new room listings, or manages existing bookings and users.

## 8. Conclusion
The "StayEase" system successfully implements a complete end-to-end hotel reservation solution. It demonstrates key concepts in modern web development including relational database design, secure user authentication, responsive UI design, and server-side logic routing. The clean code architecture and modular design make it easily scalable for future enhancements.
