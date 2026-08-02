import mysql.connector
from mysql.connector import Error

def create_connection():
    """Establish and return a database connection."""
    try:
        connection = mysql.connector.connect(
            host="localhost",
            user="root",
            password="21057",  # আপনার MySQL পাসওয়ার্ড
            database="diu_matrimony"
        )
        if connection.is_connected():
            print("[+] Successfully connected to the database.")
            return connection
    except Error as e:
        print(f"[-] Error while connecting to MySQL: {e}")
        return None
def register_user(connection):
    print("\n--- 📝 User Registration ---")
    name = input("Name: ")
    student_id = input("Student ID (e.g., 024-xxx-xxx): ")
    department = input("Department (e.g., Software Engineering): ")
    batch = input("Batch (e.g., 45): ")
    gender = input("Gender: ")
    print("Write a short bio about your lifestyle (e.g., Sleep schedule, hobbies, preferences)")
    lifestyle_bio = input("Lifestyle Bio: ")

    try:
        cursor = connection.cursor()
        # SQL Insert Query
        sql = """
        INSERT INTO users (name, student_id, department, batch, gender, lifestyle_bio)
        VALUES (%s, %s, %s, %s, %s, %s)
        """
        val = (name, student_id, department, batch, gender, lifestyle_bio)
        
        cursor.execute(sql, val)
        connection.commit()  # ডাটাবেসে চেঞ্জ সেভ করা
        print(f"\n[+] Registration successful! Welcome to DIU Matrimony, {name}.")
        
    except Error as e:
        print(f"\n[-] Registration failed. (Error: {e})")
        print("Hint: Check if the Student ID is already registered (It must be UNIQUE).")
    finally:
        if 'cursor' in locals() and cursor is not None:
            cursor.close()

def login_user(connection):
    print("\n--- 🔐 User Login ---")
    student_id = input("Enter your Student ID to login: ")
    
    try:
        cursor = connection.cursor()
        # Student ID দিয়ে ইউজারকে খোঁজার SQL Query
        sql = "SELECT * FROM users WHERE student_id = %s"
        cursor.execute(sql, (student_id,))
        
        # fetchone() দিয়ে প্রথম ম্যাচ হওয়া ডেটাটি নিয়ে আসা হবে
        user = cursor.fetchone()
        
        if user:
            print(f"\n[+] Login successful! Welcome back, {user[1]}.")
            print("\n--- Your Profile ---")
            print(f"Name: {user[1]}")
            print(f"Student ID: {user[2]}")
            print(f"Department: {user[3]}")
            print(f"Batch: {user[4]}")
            print(f"Gender: {user[5]}")
            print(f"Lifestyle Bio: {user[6]}")
            print("--------------------")
            
            # পরবর্তীতে আমরা এখানে লগইন করা ইউজারের জন্য নতুন সাব-মেনু (যেমন: Search Matches) যোগ করব
        else:
            print("\n[-] User not found. Please check your Student ID or register first.")
            
    except Error as e:
        print(f"\n[-] Login error. (Error: {e})")
    finally:
        if 'cursor' in locals() and cursor is not None:
            cursor.close()
def main():
    print("="*40)
    print("   Welcome to DIU Matrimony System   ")
    print("="*40)
    
    db_connection = create_connection()
    
    if db_connection:
        # মেনু-ড্রিভেন লুপ শুরু
        while True:
            print("\n--- Main Menu ---")
            print("1. Register ")
            print("2. Login ")
            print("3. Exit ")
            
            choice = input("Press (1/2/3): ")
            
            if choice == '1':
                if choice == '1':
                 register_user(db_connection)
            elif choice == '2':
                print("[*] Login system coming soon...")
            elif choice == '3':
                print("Thank you for using DIU Matrimony System. Goodbye!")
                break  # লুপ ভেঙে বের হয়ে যাবে
            else:
                print("[-] ভুল ইনপুট! দয়া করে 1, 2, অথবা 3 নির্বাচন করুন।")
        
        db_connection.close()
        print("[+] Connection closed automatically.")

if __name__ == "__main__":
    main()