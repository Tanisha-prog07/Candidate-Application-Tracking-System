import mysql.connector

# Create MySQL Connection
connection = mysql.connector.connect(
    host="localhost",
    user="root",
    password="232005",  
    database="candidate_db"
)

# Check Connection
if connection.is_connected():
    print("Database Connected Successfully!")
else:
    print("Database Connection Failed!")