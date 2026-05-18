from flask import Flask, render_template, request, redirect, url_for, flash, session
import mysql.connector
from werkzeug.security import generate_password_hash, check_password_hash

app = Flask(__name__)
app.secret_key = 'stayease_super_secret_key'

# Database configuration
db_config = {
    'host': 'localhost',
    'user': 'root',
    'password': 'mohanraj@292005',
    'database': 'hotel_booking_system'
}

def get_db_connection():
    return mysql.connector.connect(**db_config)

@app.route('/')
def index():
    return render_template('index.html')

@app.route('/register', methods=['GET', 'POST'])
def register():
    if request.method == 'POST':
        fullname = request.form['fullname']
        email = request.form['email']
        password = request.form['password']
        
        conn = get_db_connection()
        cursor = conn.cursor(dictionary=True)
        
        cursor.execute("SELECT * FROM users WHERE email = %s", (email,))
        if cursor.fetchone():
            flash('Email already registered!', 'danger')
            return redirect(url_for('register'))
            
        hashed_password = generate_password_hash(password)
        cursor.execute("INSERT INTO users (fullname, email, password) VALUES (%s, %s, %s)",
                       (fullname, email, hashed_password))
        conn.commit()
        cursor.close()
        conn.close()
        
        flash('Registration successful! Please login.', 'success')
        return redirect(url_for('login'))
        
    return render_template('register.html')

@app.route('/login', methods=['GET', 'POST'])
def login():
    if request.method == 'POST':
        email = request.form['email']
        password = request.form['password']
        
        conn = get_db_connection()
        cursor = conn.cursor(dictionary=True)
        cursor.execute("SELECT * FROM users WHERE email = %s", (email,))
        user = cursor.fetchone()
        cursor.close()
        conn.close()
        
        if user and check_password_hash(user['password'], password):
            session['user_id'] = user['id']
            session['fullname'] = user['fullname']
            session['role'] = user['role']
            flash('Logged in successfully!', 'success')
            if user['role'] == 'admin':
                return redirect(url_for('admin_dashboard'))
            return redirect(url_for('dashboard'))
        else:
            flash('Invalid email or password.', 'danger')
            
    return render_template('login.html')

@app.route('/logout')
def logout():
    session.clear()
    flash('You have been logged out.', 'info')
    return redirect(url_for('index'))

@app.route('/rooms')
def rooms():
    conn = get_db_connection()
    cursor = conn.cursor(dictionary=True)
    
    # Optional search/filter logic
    search = request.args.get('search', '')
    max_price = request.args.get('max_price', '')
    
    query = "SELECT * FROM rooms WHERE availability = 1"
    params = []
    
    if search:
        query += " AND (room_name LIKE %s OR description LIKE %s)"
        params.extend([f"%{search}%", f"%{search}%"])
    if max_price:
        query += " AND price <= %s"
        params.append(max_price)
        
    cursor.execute(query, tuple(params))
    rooms_data = cursor.fetchall()
    cursor.close()
    conn.close()
    
    return render_template('rooms.html', rooms=rooms_data)

@app.route('/book/<int:room_id>', methods=['GET', 'POST'])
def book(room_id):
    if 'user_id' not in session:
        flash('Please login to book a room.', 'warning')
        return redirect(url_for('login'))
        
    conn = get_db_connection()
    cursor = conn.cursor(dictionary=True)
    
    # Verify room exists
    cursor.execute("SELECT * FROM rooms WHERE id = %s AND availability = 1", (room_id,))
    room = cursor.fetchone()
    
    if not room:
        flash('Room not available.', 'danger')
        cursor.close()
        conn.close()
        return redirect(url_for('rooms'))
        
    if request.method == 'POST':
        print("DEBUG: ----- BOOKING POST REQUEST RECEIVED -----")
        try:
            # 1. Safely extract all form values
            check_in = request.form.get('check_in')
            check_out = request.form.get('check_out')
            guests = request.form.get('guests')
            user_id = session.get('user_id')
            
            print(f"DEBUG: Form data received -> Check-in: {check_in}, Check-out: {check_out}, Guests: {guests}")
            print(f"DEBUG: Session User ID -> {user_id}")
            print(f"DEBUG: Target Room ID -> {room_id}")

            # 2. Insert into database
            print("DEBUG: Executing database INSERT query...")
            insert_query = """
                INSERT INTO bookings (user_id, room_id, check_in, check_out, guests, status) 
                VALUES (%s, %s, %s, %s, %s, 'Confirmed')
            """
            cursor.execute(insert_query, (user_id, room_id, check_in, check_out, guests))
            
            # 3. Commit the transaction
            conn.commit()
            print("DEBUG: mysql.connection.commit() equivalent executed successfully! Booking saved.")
            
            # 4. Success flash and redirect
            flash('Booking confirmed successfully!', 'success')
            return redirect(url_for('dashboard'))
            
        except Exception as e:
            # 5. Handle and log errors
            print("DEBUG SQL ERROR: Failed to insert booking!")
            print(f"DEBUG SQL EXCEPTION DETAILS: {e}")
            if conn.is_connected():
                conn.rollback()
                print("DEBUG: Transaction rolled back.")
            flash('An error occurred while confirming your booking. Please try again.', 'danger')
            return redirect(url_for('book', room_id=room_id))
        finally:
            if cursor:
                cursor.close()
            if conn.is_connected():
                conn.close()
            print("DEBUG: ----- BOOKING REQUEST END -----")
            
    else:
        # GET request handling
        cursor.close()
        conn.close()
        
    return render_template('booking.html', room=room)

@app.route('/dashboard')
def dashboard():
    if 'user_id' not in session:
        flash('Please login to view your dashboard.', 'warning')
        return redirect(url_for('login'))
        
    conn = get_db_connection()
    cursor = conn.cursor(dictionary=True)
    query = """
    SELECT b.id, r.room_name, b.check_in, b.check_out, b.status 
    FROM bookings b 
    JOIN rooms r ON b.room_id = r.id 
    WHERE b.user_id = %s
    ORDER BY b.id DESC
    """
    cursor.execute(query, (session['user_id'],))
    bookings = cursor.fetchall()
    cursor.close()
    conn.close()
    
    return render_template('dashboard.html', bookings=bookings)

@app.route('/cancel/<int:booking_id>', methods=['POST'])
def cancel_booking(booking_id):
    print("=========================================")
    print("DEBUG: ROUTE HIT -> /cancel/<booking_id>")
    print(f"DEBUG: booking_id received from URL = {booking_id}")
    
    if 'user_id' not in session:
        print("DEBUG: user_id NOT in session, redirecting to login.")
        flash('Please login to cancel a booking.', 'warning')
        return redirect(url_for('login'))
        
    user_id = session['user_id']
    print(f"DEBUG: session user_id = {user_id}")
    
    conn = get_db_connection()
    cursor = conn.cursor()
    
    try:
        cancel_query = "UPDATE bookings SET status = 'Cancelled' WHERE id = %s AND user_id = %s"
        print(f"DEBUG: EXECUTING SQL QUERY -> {cancel_query}")
        print(f"DEBUG: SQL PARAMS -> id={booking_id}, user_id={user_id}")
        
        cursor.execute(cancel_query, (booking_id, user_id))
        
        print(f"DEBUG: cursor.rowcount = {cursor.rowcount}")
        
        if cursor.rowcount > 0:
            conn.commit()
            print("DEBUG: mysql.connection.commit() equivalent executed successfully! Transaction committed.")
            flash('Booking cancelled successfully!', 'success')
        else:
            print("DEBUG: Query updated 0 rows! EXACT REASON: Either the booking ID does not exist in the database, the booking does not belong to this user_id, or the status was already set to 'Cancelled'.")
            flash('Failed to cancel. Booking not found or unauthorized access.', 'danger')
            
    except Exception as e:
        print(f"DEBUG ERROR: Exception occurred while cancelling booking: {e}")
        if conn.is_connected():
            conn.rollback()
            print("DEBUG: Transaction rolled back due to error.")
        flash('An internal error occurred. Could not cancel booking.', 'danger')
    finally:
        if cursor:
            cursor.close()
        if conn.is_connected():
            conn.close()
        print("DEBUG: ----- CANCEL BOOKING REQUEST END -----")
        print("=========================================")
        
    return redirect(url_for('dashboard'))

# --- ADMIN ROUTES ---
@app.route('/admin')
def admin_dashboard():
    if session.get('role') != 'admin':
        flash('Unauthorized access!', 'danger')
        return redirect(url_for('index'))
        
    conn = get_db_connection()
    cursor = conn.cursor(dictionary=True)
    
    cursor.execute("SELECT * FROM rooms")
    rooms = cursor.fetchall()
    
    cursor.execute("""
    SELECT b.id, u.fullname, r.room_name, b.check_in, b.check_out, b.status 
    FROM bookings b 
    JOIN users u ON b.user_id = u.id 
    JOIN rooms r ON b.room_id = r.id
    ORDER BY b.id DESC
    """)
    bookings = cursor.fetchall()
    
    cursor.execute("SELECT id, fullname, email, role FROM users")
    users = cursor.fetchall()
    
    cursor.close()
    conn.close()
    
    return render_template('admin.html', rooms=rooms, bookings=bookings, users=users)

@app.route('/admin/add_room', methods=['POST'])
def add_room():
    if session.get('role') != 'admin':
        return redirect(url_for('index'))
        
    room_name = request.form['room_name']
    price = request.form['price']
    description = request.form['description']
    
    conn = get_db_connection()
    cursor = conn.cursor()
    cursor.execute("INSERT INTO rooms (room_name, price, description, image) VALUES (%s, %s, %s, 'default.jpg')",
                   (room_name, price, description))
    conn.commit()
    cursor.close()
    conn.close()
    
    flash('Room added successfully.', 'success')
    return redirect(url_for('admin_dashboard'))

@app.route('/admin/delete_room/<int:room_id>', methods=['POST'])
def delete_room(room_id):
    if session.get('role') != 'admin':
        return redirect(url_for('index'))
        
    conn = get_db_connection()
    cursor = conn.cursor()
    cursor.execute("DELETE FROM rooms WHERE id = %s", (room_id,))
    conn.commit()
    cursor.close()
    conn.close()
    
    flash('Room deleted successfully.', 'success')
    return redirect(url_for('admin_dashboard'))

@app.route('/admin/delete_user/<int:user_id>', methods=['POST'])
def delete_user(user_id):
    if session.get('role') != 'admin':
        return redirect(url_for('index'))
        
    conn = get_db_connection()
    cursor = conn.cursor()
    cursor.execute("DELETE FROM users WHERE id = %s", (user_id,))
    conn.commit()
    cursor.close()
    conn.close()
    
    flash('User deleted successfully.', 'success')
    return redirect(url_for('admin_dashboard'))

if __name__ == '__main__':
    app.run(debug=True)
