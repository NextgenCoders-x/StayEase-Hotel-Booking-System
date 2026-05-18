CREATE DATABASE IF NOT EXISTS hotel_booking_system;

USE hotel_booking_system;

CREATE TABLE IF NOT EXISTS users (
    id INT AUTO_INCREMENT PRIMARY KEY,
    fullname VARCHAR(255) NOT NULL,
    email VARCHAR(255) UNIQUE NOT NULL,
    password VARCHAR(255) NOT NULL
);

CREATE TABLE IF NOT EXISTS rooms (
    id INT AUTO_INCREMENT PRIMARY KEY,
    room_name VARCHAR(255) NOT NULL,
    price DECIMAL(10, 2) NOT NULL,
    description TEXT,
    image VARCHAR(255),
    availability BOOLEAN DEFAULT TRUE
);

CREATE TABLE IF NOT EXISTS bookings (
    id INT AUTO_INCREMENT PRIMARY KEY,
    user_id INT NOT NULL,
    room_id INT NOT NULL,
    check_in DATE NOT NULL,
    check_out DATE NOT NULL,
    guests INT NOT NULL,
    status VARCHAR(50) DEFAULT 'Confirmed',
    FOREIGN KEY (user_id) REFERENCES users(id) ON DELETE CASCADE,
    FOREIGN KEY (room_id) REFERENCES rooms(id) ON DELETE CASCADE
);

-- Insert some dummy rooms
INSERT INTO rooms (room_name, price, description, image, availability) VALUES 
('Standard Room', 100.00, 'A comfortable standard room with all basic amenities.', 'standard.jpg', 1),
('Deluxe Room', 150.00, 'A spacious room with a beautiful city view and premium services.', 'deluxe.jpg', 1),
('Luxury Suite', 300.00, 'A luxury suite with a king-size bed, jacuzzi, and ocean view.', 'suite.jpg', 1),
('Family Room', 200.00, 'Perfect for families, includes two double beds and extra space.', 'family.jpg', 1)
ON DUPLICATE KEY UPDATE room_name=room_name;
