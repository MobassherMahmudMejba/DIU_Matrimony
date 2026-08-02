import mysql.connector
import hashlib
import difflib
from mysql.connector import Error
from datetime import datetime

def calculate_university_time(student_id):
    """
    স্টুডেন্ট আইডি (যেমন: 252-35-316) থেকে Batch Initial (252) আলাদা করে 
    অ্যাডমিশন ইয়ার, ইনটেক এবং ইউনিভার্সিটিতে কাটানো সময় বের করবে।
    """
    parts = student_id.split('-')
    if len(parts) >= 1:
        batch_initial = parts[0].strip()
        
        # ব্যাচ ইনিশিয়াল ৩ ডিজিটের নাম্বার কিনা তা চেক করা
        if len(batch_initial) == 3 and batch_initial.isdigit():
            # প্রথম ২ ডিজিট ইয়ার (25 -> 2025)
            admission_year = 2000 + int(batch_initial[:2])
            
            # ৩য় ডিজিট ইনটেক (1, 2, or 3)
            intake_code = int(batch_initial[2])
            intakes = {1: "1st (Spring)", 2: "2nd (Summer)", 3: "3rd (Fall)"}
            intake_str = intakes.get(intake_code, f"{intake_code}th")
            
            # বর্তমান সময় অনুযায়ী ইউনিভার্সিটিতে কত বছর হলো তার হিসাব
            current_year = datetime.now().year
            years_passed = current_year - admission_year
            
            time_status = f"{years_passed} year(s)" if years_passed > 0 else "Less than a year (Fresher)"
            
            return f"Initial: {batch_initial} | Admitted: {admission_year}, {intake_str} | Time in Uni: {time_status}"
            
    return "Invalid ID Format"

def hash_password(password):
    return hashlib.sha256(password.encode()).hexdigest()

def calculate_match_score(bio1, bio2):
    """দুটি বায়োর মধ্যে টেক্সট সিমিলারিটি চেক করে শতকরা (Percentage) স্কোর রিটার্ন করবে।"""
    if not bio1 or not bio2:
        return 0.0
    # SequenceMatcher দিয়ে দুটি স্ট্রিংয়ের মিল বের করা হচ্ছে
    similarity = difflib.SequenceMatcher(None, bio1.lower(), bio2.lower()).ratio()
    return round(similarity * 100, 2)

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
    
    # প্রথম ইনপুটেই ব্যাক করার অপশন
    name = input("Name (or type 'b' to go back): ")
    if name.strip().lower() == 'b':
        return
        
    student_id = input("Student ID (e.g., 024-xxx-xxx): ")
    password = input("Password: ")
    department = input("Department (e.g., Software Engineering): ")
    batch = input("Batch (e.g., 45): ")
    
    # জেন্ডার ইনপুটের জন্য লুপ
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
    
    # --- নতুন আপডেটেড বায়ো ইনপুট সেকশন ---
    print("\n--- 📝 Lifestyle & Preferences (For Better AI Match) ---")
    print("Please answer these briefly to help us find the best match for you:")
    
    sleep_habit = input("1. Sleep Schedule (e.g., Sleep at 10 PM, wake up at 5 AM): ")
    hobbies = input("2. Hobbies & Interests (e.g., Competitive programming, watching Anime): ")
    food_pref = input("3. Food Preferences (e.g., Oats, Masala Tea, Chickpeas): ")
    career_goal = input("4. Future Goals (e.g., Data Science, Cyber Security, AI): ")
    
    # সব উত্তর একসাথে জুড়ে একটি বিস্তারিত বায়ো তৈরি করা হচ্ছে
    lifestyle_bio = f"Sleep: {sleep_habit} | Hobbies: {hobbies} | Food: {food_pref} | Goals: {career_goal}"

    hashed_password = hash_password(password)

    try:
        cursor = connection.cursor()
        sql = """
        INSERT INTO users (name, student_id, password, department, batch, gender, hometown, lifestyle_bio)
        VALUES (%s, %s, %s, %s, %s, %s, %s, %s)
        """
        val = (name, student_id, hashed_password, department, batch, gender, hometown, lifestyle_bio)
        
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
    
    # প্রথম ইনপুটেই ব্যাক করার অপশন
    student_id = input("Enter your Student ID (or type 'b' to go back): ")
    if student_id.strip().lower() == 'b':
        return
        
    password = input("Enter your Password: ")
    
    hashed_password = hash_password(password)
    
    try:
        cursor = connection.cursor()
        sql = "SELECT name, student_id, department, batch, gender, hometown, lifestyle_bio FROM users WHERE student_id = %s AND password = %s"
        cursor.execute(sql, (student_id, hashed_password))
        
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
    
    current_user_bio = str(current_user[6])
    
    print("1. View ALL Matches")
    print("2. Filter by Home Town")
    print("3. Filter by Batch")
    print("4. Filter by Department")
    print("5. Filter by Batch AND Home Town")
    print("6. 🧠 AI Match by Bio Similarity (Smart Match)")
    print("7. ⬅️ Go Back")
    
    filter_choice = input("Choose an option (1-7): ")
    
    if filter_choice == '7':
        return
    
    # কোয়েরিতে student_id যুক্ত করা হয়েছে
    sql = "SELECT name, student_id, department, batch, hometown, lifestyle_bio FROM users WHERE LOWER(TRIM(gender)) = %s"
    params = [target_gender]
    
    is_ai_match = False
    
    if filter_choice == '2':
        city = input("Enter Home Town to search (e.g., Noakhali): ")
        sql += " AND LOWER(TRIM(hometown)) = %s"
        params.append(city.strip().lower())
    elif filter_choice == '3':
        batch_no = input("Enter Department Batch to search (e.g., 45): ")
        sql += " AND TRIM(batch) = %s"
        params.append(batch_no.strip())
    elif filter_choice == '4':
        dept = input("Enter Department to search (e.g., SWE): ")
        sql += " AND LOWER(TRIM(department)) = %s"
        params.append(dept.strip().lower())
    elif filter_choice == '5':
        batch_no = input("Enter Department Batch to search (e.g., 45): ")
        city = input("Enter Home Town to search (e.g., Noakhali): ")
        sql += " AND TRIM(batch) = %s AND LOWER(TRIM(hometown)) = %s"
        params.extend([batch_no.strip(), city.strip().lower()])
    elif filter_choice == '6':
        is_ai_match = True
        print("\n[🧠] Calculating AI Match Scores based on lifestyle bio...")
    elif filter_choice == '1':
        pass 
    else:
        print("\n[-] Invalid choice. Returning to Dashboard...")
        return
        
    try:
        cursor = connection.cursor()
        cursor.execute(sql, tuple(params))
        
        matches = cursor.fetchall()
        
        if matches:
            if is_ai_match:
                scored_matches = []
                for match in matches:
                    target_bio = match[5] # Index 5 is lifestyle_bio now
                    score = calculate_match_score(current_user_bio, target_bio)
                    scored_matches.append((score, match))
                
                scored_matches.sort(key=lambda x: x[0], reverse=True)
                
                print(f"\nFound {len(scored_matches)} potential AI match(es):\n")
                for idx, (score, match) in enumerate(scored_matches, 1):
                    match_quality = "🔥 High Match" if score > 40 else "👍 Good Match" if score > 20 else "💡 Low Match"
                    uni_time = calculate_university_time(match[1]) # Index 1 is student_id
                    
                    print(f"[{idx}] {match_quality} | Score: {score}%")
                    print(f"    Name: {match[0]} | Dept: {match[2]} | Dept Batch: {match[3]} | Home Town: {match[4]}")
                    print(f"    Varsity Timeline: {uni_time}")
                    print(f"    Bio: {match[5]}")
                    print("-" * 50)
            else:
                print(f"\nFound {len(matches)} potential match(es):\n")
                for idx, match in enumerate(matches, 1):
                    uni_time = calculate_university_time(match[1]) # Index 1 is student_id
                    
                    print(f"[{idx}] Name: {match[0]} | Dept: {match[2]} | Dept Batch: {match[3]} | Home Town: {match[4]}")
                    print(f"    Varsity Timeline: {uni_time}")
                    print(f"    Bio: {match[5]}")
                    print("-" * 50)
        else:
            print("\nNo matches found with the given criteria. Check back later!")
            
    except Error as e:
        print(f"[-] Error fetching matches: {e}")
    finally:
        if 'cursor' in locals() and cursor is not None:
            cursor.close()1

def view_profile(connection, student_id):
    print("\n--- 👤 Your Profile ---")
    try:
        cursor = connection.cursor()
        sql = "SELECT name, student_id, department, batch, gender, hometown, lifestyle_bio FROM users WHERE student_id = %s"
        cursor.execute(sql, (student_id,))
        
        user = cursor.fetchone()
        
        if user:
            uni_time = calculate_university_time(user[1])
            
            print(f"Name: {user[0]}")
            print(f"Student ID: {user[1]}")
            print(f"University Timeline: {uni_time}") # নতুন লাইন অ্যাড করা হলো
            print(f"Department: {user[2]}")
            print(f"Dept Batch: {user[3]}")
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
            hashed_new_val = hash_password(new_val)
            sql = "UPDATE users SET password = %s WHERE student_id = %s"
            cursor.execute(sql, (hashed_new_val, student_id))
            print("\n[+] Password updated successfully!")
            
        elif choice == '2':
            new_val = input("Enter new Home Town: ")
            sql = "UPDATE users SET hometown = %s WHERE student_id = %s"
            cursor.execute(sql, (new_val, student_id))
            print("\n[+] Home Town updated successfully!")
            
        elif choice == '3':
            print("\nRe-enter your lifestyle details for a fresh AI match:")
            sleep_habit = input("1. Sleep Schedule: ")
            hobbies = input("2. Hobbies & Interests: ")
            food_pref = input("3. Food Preferences: ")
            career_goal = input("4. Future Goals: ")
            
            new_bio = f"Sleep: {sleep_habit} | Hobbies: {hobbies} | Food: {food_pref} | Goals: {career_goal}"
            
            sql = "UPDATE users SET lifestyle_bio = %s WHERE student_id = %s"
            cursor.execute(sql, (new_bio, student_id))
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
    student_id = current_user[1] 
    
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
        while True:
            print("\n--- Main Menu ---")
            print("1. Register ")
            print("2. Login ")
            print("3. Exit ")
            
            choice = input("Press (1/2/3): ")
            
            if choice == '1':
                register_user(db_connection)
            elif choice == '2':
                login_user(db_connection) 
            elif choice == '3':
                print("Thank you for using DIU Matrimony System. Goodbye!")
                break 
            else:
                print("[-] ভুল ইনপুট! দয়া করে 1, 2, অথবা 3 নির্বাচন করুন।")
        
        db_connection.close()
        print("[+] Connection closed automatically.")

if __name__ == "__main__":
    main()