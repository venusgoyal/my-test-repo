import mysql.connector

def connect_to_database():
    try:
        # Connect to MySQL
        connection = mysql.connector.connect(
            #host="mysql-container",
            host="localhost",
            port=3306,
            user="root",
            password="password",
            database="mysql"
        )

        if connection.is_connected():
            print("✅ Connected to MySQL!")

            cursor = connection.cursor()
            cursor.execute("SELECT Host, User FROM user")

            rows = cursor.fetchall()
            print("\nUser Table:")
            for i, row in enumerate(rows, start=1):
                print(f"Record {i} ==> Host: {row[0]}, User: {row[1]}")


    except mysql.connector.Error as err:
        print(f"❌ Error: {err}")

    finally:
        if 'cursor' in locals():
            cursor.close()
        if 'connection' in locals() and connection.is_connected():
            connection.close()
            print("🔒 MySQL connection closed.")

if __name__ == "__main__":
    connect_to_database()
