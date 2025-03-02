import mysql.connector
from prettytable import PrettyTable

# Replace with your MySQL connection details
db_config = {
    'host': 'localhost',
    'user': 'root',
    'password': 'admin',
    'database': 'world'
}

# Establishing the connection
try:
    connection = mysql.connector.connect(**db_config)
    
    if connection.is_connected():
        print("Successfully connected to MySQL")
        
        cursor = connection.cursor()
        
        # Example query
        cursor.execute("SELECT Name FROM country")
        
        # Fetch all rows from the result
        results = cursor.fetchall()
        
        # Create a PrettyTable object
        table = PrettyTable()
        table.field_names = ["City Name"]  # Column name
        
        # Add rows to the table
        for row in results:
            table.add_row(row)
        
        # Print the table
        print(table)

except mysql.connector.Error as err:
    print(f"Error: {err}")
finally:
    if connection.is_connected():
        cursor.close()
        connection.close()
        print("Connection closed")
