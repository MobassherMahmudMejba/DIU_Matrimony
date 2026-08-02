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
    password = input("Password: ")
    department = input("Department (e.g., Software Engineering): ")
    batch = input("Batch (e.g., 45): ")
    
    # জেন্ডার ইনপুটের জন্য লুপ (m বা f ছাড়া অন্য কিছু দিলে আবার চাইবে)
    while True:
        g_input = input("Gender (Press 'm' for Male, 'f' for Female): ").strip().lower()
        if g_input == 'm':
            gender = "Male"
            break
        elif g_input == 'f':
            gender = "Female"
            break
        else:
            print("[-] Invalid input! Please press 'm' or 'f'.")
            
    hometown = input("Home Town (e.g., Noakhali): ")
    print("Write a short bio about your lifestyle (e.g., Sleep schedule, hobbies, preferences)")
    lifestyle_bio = input("Lifestyle Bio: ")

    try:
        cursor = connection.cursor()
        sql = """
        INSERT INTO users (name, student_id, password, department, batch, gender, hometown, lifestyle_bio)
        VALUES (%s, %s, %s, %s, %s, %s, %s, %s)
        """
        val = (name, student_id, password, department, batch, gender, hometown, lifestyle_bio)
        
        cursor.execute(sql, val)
        connection.commit()
        print(f"\n[+] Registration successful! Welcome to DIU Matrimony, {name}.")
        
    except Error as e:
        print(f"\n[-] Registration failed. (Error: {e})")
        print("Hint: Check if the Student ID is already registered.")
    finally:
        if 'cursor' in locals() and cursor is not None:
            cursor.close()

def login_user(connection):
    print("\n--- 🔐 User Login ---")
    student_id = input("Enter your Student ID: ")
    password = input("Enter your Password: ")
    
    try:
        cursor = connection.cursor()
        # নির্দিষ্ট ফিল্ড ফেচ করছি যাতে ইনডেক্স বুঝতে সুবিধা হয়
        sql = "SELECT name, student_id, department, batch, gender, hometown, lifestyle_bio FROM users WHERE student_id = %s AND password = %s"
        cursor.execute(sql, (student_id, password))
        
        user = cursor.fetchone()
        
        if user:
            print(f"\n[+] Login successful! Welcome back, {user[0]}.")
          
            
            user_dashboard(connection, user)
            
        else:
            print("\n[-] Invalid Student ID or Password! Please try again.")
            
    except Error as e:
        print(f"\n[-] Login error. (Error: {e})")
    finally:
        if 'cursor' in locals() and cursor is not None:
            cursor.close()
def show_matches(connection, current_user):
    print("\n--- 💖 Suggested Matches ---")
    
    raw_gender = str(current_user[4])
    user_gender = raw_gender.strip().lower()
    target_gender = "female" if user_gender == "male" else "male"
    
    # সাব-মেনু: ফিল্টার অপশন
    print("1. View ALL Matches")
    print("2. Filter by Home Town")
    print("3. Filter by Batch")
    print("4. Filter by Department")
    print("5. Filter by Batch AND Home Town")
    
    filter_choice = input("Choose an option (1-5): ")
    
    # বেসিক SQL Query
    sql = "SELECT name, department, batch, hometown, lifestyle_bio FROM users WHERE LOWER(TRIM(gender)) = %s"
    params = [target_gender] # প্যারামিটার লিস্ট
    
    if filter_choice == '2':
        city = input("Enter Home Town to search (e.g., Noakhali): ")
        sql += " AND LOWER(TRIM(hometown)) = %s"
        params.append(city.strip().lower())
        
    elif filter_choice == '3':
        batch_no = input("Enter Batch to search (e.g., 45): ")
        sql += " AND TRIM(batch) = %s"
        params.append(batch_no.strip())
        
    elif filter_choice == '4':
        dept = input("Enter Department to search (e.g., SWE): ")
        sql += " AND LOWER(TRIM(department)) = %s"
        params.append(dept.strip().lower())
        
    elif filter_choice == '5':
        batch_no = input("Enter Batch to search (e.g., 45): ")
        city = input("Enter Home Town to search (e.g., Noakhali): ")
        # দুটোর জন্যই AND কন্ডিশন যোগ করছি
        sql += " AND TRIM(batch) = %s AND LOWER(TRIM(hometown)) = %s"
        params.extend([batch_no.strip(), city.strip().lower()])
        
    elif filter_choice != '1':
        print("[-] Invalid choice. Showing all matches by default.")
        
    try:
        cursor = connection.cursor()
        cursor.execute(sql, tuple(params))
        
        matches = cursor.fetchall()
        
        if matches:
            print(f"\nFound {len(matches)} potential match(es):\n")
            for idx, match in enumerate(matches, 1):
                print(f"[{idx}] Name: {match[0]} | Dept: {match[1]} | Batch: {match[2]} | Home Town: {match[3]}")
                print(f"    Bio: {match[4]}")
                print("-" * 30)
        else:
            print("\nNo matches found with the given criteria. Check back later!")
            
    except Error as e:
        print(f"[-] Error fetching matches: {e}")
    finally:
        if 'cursor' in locals() and cursor is not None:
            cursor.close()

def view_profile(connection, student_id):
    print("\n--- 👤 Your Profile ---")
    try:
        cursor = connection.cursor()
        # ডাটাবেস থেকে ইউজারের আপডেট করা লেটেস্ট ডেটা নিয়ে আসছি
        sql = "SELECT name, student_id, department, batch, gender, hometown, lifestyle_bio FROM users WHERE student_id = %s"
        cursor.execute(sql, (student_id,))
        
        user = cursor.fetchone()
        
        if user:
            print(f"Name: {user[0]}")
            print(f"Student ID: {user[1]}")
            print(f"Department: {user[2]}")
            print(f"Batch: {user[3]}")
            print(f"Gender: {user[4]}")
            print(f"Home Town: {user[5]}")
            print(f"Lifestyle Bio: {user[6]}")
            print("------------------------")
        else:
            print("[-] Profile not found!")
            
    except Error as e:
        print(f"[-] Error fetching profile: {e}")
    finally:
        if 'cursor' in locals() and cursor is not None:
            cursor.close()
def update_profile(connection, current_user):
    # current_user[1] হলো student_id (যেহেতু login এর সময় এটি ২য় পজিশনে ফেচ করা হয়েছিল)
    student_id = current_user[1] 
    
    print("\n--- 🛠️ Update Profile ---")
    print("1. Update Password")
    print("2. Update Home Town")
    print("3. Update Lifestyle Bio")
    print("4. Go Back")
    
    choice = input("What would you like to update? (1-4): ")
    
    if choice == '4':
        return

    try:
        cursor = connection.cursor()
        
        if choice == '1':
            new_val = input("Enter new Password: ")
            sql = "UPDATE users SET password = %s WHERE student_id = %s"
            cursor.execute(sql, (new_val, student_id))
            print("\n[+] Password updated successfully!")
            
        elif choice == '2':
            new_val = input("Enter new Home Town: ")
            sql = "UPDATE users SET hometown = %s WHERE student_id = %s"
            cursor.execute(sql, (new_val, student_id))
            print("\n[+] Home Town updated successfully!")
            
        elif choice == '3':
            new_val = input("Enter new Lifestyle Bio: ")
            sql = "UPDATE users SET lifestyle_bio = %s WHERE student_id = %s"
            cursor.execute(sql, (new_val, student_id))
            print("\n[+] Lifestyle Bio updated successfully!")
            
        else:
            print("\n[-] Invalid choice.")
            return
            
        connection.commit()
        
    except Error as e:
        print(f"\n[-] Failed to update profile: {e}")
    finally:
        if 'cursor' in locals() and cursor is not None:
            cursor.close()
def user_dashboard(connection, current_user):
    student_id = current_user[1] # ইউজারের আইডিটা আলাদা করে রাখলাম
    
    while True:
        print(f"\n=== 🏠 Welcome to your Dashboard, {current_user[0]} ===")
        print("1. View Profile")
        print("2. View Matches")
        print("3. Update Profile")
        print("4. Logout")
        
        choice = input("Enter your choice (1-4): ")
        
        if choice == '1':
            view_profile(connection, student_id)
        elif choice == '2':
            show_matches(connection, current_user)
        elif choice == '3':
            update_profile(connection, current_user)
        elif choice == '4':
            print(f"Logging out... See you soon, {current_user[0]}!")
            break
        else:
            print("[-] Invalid choice. Please try again.")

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
                register_user(db_connection)
            elif choice == '2':
                login_user(db_connection)  # <-- এখানে লগইন ফাংশনটি বসানো হলো
            elif choice == '3':
                print("Thank you for using DIU Matrimony System. Goodbye!")
                break  # লুপ ভেঙে বের হয়ে যাবে
            else:
                print("[-] ভুল ইনপুট! দয়া করে 1, 2, অথবা 3 নির্বাচন করুন।")
        
        db_connection.close()
        print("[+] Connection closed automatically.")
if __name__ == "__main__":
    main() 