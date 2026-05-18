import mysql.connector

# Connect to MySQL Server (no database selected yet)
db_connection = mysql.connector.connect(
    host="localhost",
    user="root",
    password="mohanraj@292005"
)

cursor = db_connection.cursor()

# Read the SQL file
with open('database.sql', 'r') as file:
    sql_script = file.read()

# Execute each statement
# splitting by semicolon
for statement in sql_script.split(';'):
    if statement.strip():
        print(f"Executing: {statement.strip()[:50]}...")
        cursor.execute(statement)

db_connection.commit()
cursor.close()
db_connection.close()

print("Database initialized successfully.")
