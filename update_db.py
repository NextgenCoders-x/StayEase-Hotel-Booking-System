import mysql.connector

try:
    db_connection = mysql.connector.connect(
        host="localhost",
        user="root",
        password="mohanraj@292005",
        database="hotel_booking_system"
    )
    cursor = db_connection.cursor()
    cursor.execute("ALTER TABLE users ADD COLUMN role VARCHAR(20) DEFAULT 'user'")
    
    # Create an admin user
    from werkzeug.security import generate_password_hash
    pw_hash = generate_password_hash('admin123')
    cursor.execute("INSERT INTO users (fullname, email, password, role) VALUES (%s, %s, %s, %s)", 
                   ('System Admin', 'admin@stayease.com', pw_hash, 'admin'))
    
    db_connection.commit()
    print("Added role column and admin user.")
except Exception as e:
    print(f"Error (maybe column already exists): {e}")
finally:
    if 'db_connection' in locals() and db_connection.is_connected():
        cursor.close()
        db_connection.close()
