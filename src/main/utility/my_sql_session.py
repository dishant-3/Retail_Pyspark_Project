import mysql.connector
import platform

def get_mysql_connection():
    connection = mysql.connector.connect(
        host="localhost",
        user="root",
        password="Pune@2026",
        database="mk_de_project"
    )
    return connection

# print(platform.architecture())
# try:
#     conn = mysql.connector.connect(host="localhost", user="root", password="Pune@2026", database="mk_de_project")
#     print("Connection successful!")
#     conn.close()
# except Exception as e:
#     print(f"Connection failed: {e}")

















# connection = mysql.connector.connect(
#     host="localhost",
#     user="root",
#     password="password",
#     database="manish"
# )
#
# # Check if the connection is successful
# if connection.is_connected():
#     print("Connected to MySQL database")
#
# cursor = connection.cursor()
#
# # Execute a SQL query
# query = "SELECT * FROM manish.testing"
# cursor.execute(query)
#
# # Fetch and print the results
# for row in cursor.fetchall():
#     print(row)
#
# # Close the cursor
# cursor.close()
#
# connection.close()
