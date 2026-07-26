from database import connection


# -------------------- Add Candidate --------------------
def add_candidate():
    cursor = connection.cursor()

    name = input("Enter Name: ").strip()

    while True:
        email = input("Enter Email: ").strip()
        if "@" in email and "." in email:
            break
        print("Invalid Email!")

    while True:
        phone = input("Enter Phone Number: ").strip()
        if phone.isdigit() and len(phone) == 10:
            break
        print("Phone number must contain exactly 10 digits!")

    qualification = input("Enter Qualification: ").strip()
    skills = input("Enter Skills: ").strip()

    while True:
        status = input("Enter Status (Applied/Interview/Selected/Rejected): ").strip().title()
        if status in ["Applied", "Interview", "Selected", "Rejected"]:
            break
        print("Invalid Status!")

    # Duplicate email check
    cursor.execute("SELECT * FROM candidates WHERE email=%s", (email,))
    if cursor.fetchone():
        print("Email already exists!")
        cursor.close()
        return

    query = """
    INSERT INTO candidates
    (name,email,phone,qualification,skills,status)
    VALUES (%s,%s,%s,%s,%s,%s)
    """

    try:
        cursor.execute(query, (name, email, phone, qualification, skills, status))
        connection.commit()
        print("Candidate Added Successfully!")

    except Exception as e:
        print("Error:", e)

    finally:
        cursor.close()


# -------------------- View Candidates --------------------
def view_candidates():
    cursor = connection.cursor()

    cursor.execute("SELECT * FROM candidates")
    candidates = cursor.fetchall()

    if not candidates:
        print("No Candidates Found!")
    else:
        for candidate in candidates:
            print("\n" + "=" * 55)
            print(f"Candidate ID : {candidate[0]}")
            print(f"Name         : {candidate[1]}")
            print(f"Email        : {candidate[2]}")
            print(f"Phone        : {candidate[3]}")
            print(f"Qualification: {candidate[4]}")
            print(f"Skills       : {candidate[5]}")
            print(f"Status       : {candidate[6]}")
            print("=" * 55)

    cursor.close()


# -------------------- Search Candidate --------------------
def search_candidate():
    cursor = connection.cursor()

    candidate_id = input("Enter Candidate ID: ")

    query = "SELECT * FROM candidates WHERE candidate_id=%s"

    cursor.execute(query, (candidate_id,))
    candidate = cursor.fetchone()

    if candidate:
        print("\nCandidate Found")
        print("=" * 55)
        print(f"Candidate ID : {candidate[0]}")
        print(f"Name         : {candidate[1]}")
        print(f"Email        : {candidate[2]}")
        print(f"Phone        : {candidate[3]}")
        print(f"Qualification: {candidate[4]}")
        print(f"Skills       : {candidate[5]}")
        print(f"Status       : {candidate[6]}")
        print("=" * 55)
    else:
        print("Candidate Not Found!")

    cursor.close()


# -------------------- Update Candidate --------------------
def update_candidate():
    cursor = connection.cursor()

    candidate_id = input("Enter Candidate ID: ")

    while True:
        status = input("Enter New Status (Applied/Interview/Selected/Rejected): ").strip().title()

        if status in ["Applied", "Interview", "Selected", "Rejected"]:
            break

        print("Invalid Status!")

    query = "UPDATE candidates SET status=%s WHERE candidate_id=%s"

    cursor.execute(query, (status, candidate_id))
    connection.commit()

    if cursor.rowcount > 0:
        print("Status Updated Successfully!")
    else:
        print("Candidate Not Found!")

    cursor.close()


# -------------------- Delete Candidate --------------------
def delete_candidate():
    cursor = connection.cursor()

    candidate_id = input("Enter Candidate ID: ")

    confirm = input("Are you sure you want to delete this candidate? (yes/no): ").strip().lower()

    if confirm != "yes":
        print("Delete Cancelled!")
        cursor.close()
        return

    query = "DELETE FROM candidates WHERE candidate_id=%s"

    cursor.execute(query, (candidate_id,))
    connection.commit()

    if cursor.rowcount > 0:
        print("Candidate Deleted Successfully!")
    else:
        print("Candidate Not Found!")

    cursor.close()


# -------------------- Total Candidates --------------------
def total_candidates():
    cursor = connection.cursor()

    cursor.execute("SELECT COUNT(*) FROM candidates")
    total = cursor.fetchone()

    print(f"\nTotal Candidates : {total[0]}")

    cursor.close()


# -------------------- Filter by Status --------------------
def filter_by_status():
    cursor = connection.cursor()

    status = input("Enter Status (Applied/Interview/Selected/Rejected): ").strip().title()

    query = "SELECT * FROM candidates WHERE status=%s"

    cursor.execute(query, (status,))
    candidates = cursor.fetchall()

    if candidates:
        for candidate in candidates:
            print("\n" + "=" * 55)
            print(f"Candidate ID : {candidate[0]}")
            print(f"Name         : {candidate[1]}")
            print(f"Email        : {candidate[2]}")
            print(f"Phone        : {candidate[3]}")
            print(f"Qualification: {candidate[4]}")
            print(f"Skills       : {candidate[5]}")
            print(f"Status       : {candidate[6]}")
            print("=" * 55)
    else:
        print("No Candidates Found!")

    cursor.close()


# -------------------- Sort Candidates --------------------
def sort_candidates():
    cursor = connection.cursor()

    print("\nSort Candidates By")
    print("1. Name")
    print("2. Status")

    choice = input("Enter Choice: ")

    if choice == "1":
        query = "SELECT * FROM candidates ORDER BY name ASC"
    elif choice == "2":
        query = "SELECT * FROM candidates ORDER BY status ASC"
    else:
        print("Invalid Choice!")
        cursor.close()
        return

    cursor.execute(query)
    candidates = cursor.fetchall()

    if candidates:
        for candidate in candidates:
            print("\n" + "=" * 55)
            print(f"Candidate ID : {candidate[0]}")
            print(f"Name         : {candidate[1]}")
            print(f"Email        : {candidate[2]}")
            print(f"Phone        : {candidate[3]}")
            print(f"Qualification: {candidate[4]}")
            print(f"Skills       : {candidate[5]}")
            print(f"Status       : {candidate[6]}")
            print("=" * 55)
    else:
        print("No Candidates Found!")

    cursor.close()