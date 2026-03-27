from connect import get_connection


def call_upsert_contact():
    name = input("Enter name: ")
    phone = input("Enter phone: ")

    conn = get_connection()
    cur = conn.cursor()

    try:
        cur.execute("CALL upsert_contact(%s, %s)", (name, phone))
        conn.commit()
        print("Contact inserted or updated successfully.")
    except Exception as e:
        conn.rollback()
        print("Error:", e)
    finally:
        cur.close()
        conn.close()


def search_contacts():
    pattern = input("Enter search pattern: ")

    conn = get_connection()
    cur = conn.cursor()

    try:
        cur.execute("SELECT * FROM search_contacts(%s)", (pattern,))
        rows = cur.fetchall()

        if rows:
            print("\nFound contacts:")
            for row in rows:
                print(row)
        else:
            print("No contacts found.")
    except Exception as e:
        print("Error:", e)
    finally:
        cur.close()
        conn.close()


def insert_many_contacts():
    print("Enter names separated by comma:")
    names_input = input()
    print("Enter phones separated by comma:")
    phones_input = input()

    names = [name.strip() for name in names_input.split(",")]
    phones = [phone.strip() for phone in phones_input.split(",")]

    conn = get_connection()
    cur = conn.cursor()

    try:
        cur.execute("CALL insert_many_contacts(%s, %s)", (names, phones))
        conn.commit()
        print("Bulk insert procedure executed.")
        print("If some phones were invalid, they were skipped.")
    except Exception as e:
        conn.rollback()
        print("Error:", e)
    finally:
        cur.close()
        conn.close()


def get_paginated_contacts():
    try:
        limit = int(input("Enter limit: "))
        offset = int(input("Enter offset: "))
    except ValueError:
        print("Limit and offset must be integers.")
        return

    conn = get_connection()
    cur = conn.cursor()

    try:
        cur.execute("SELECT * FROM get_contacts_paginated(%s, %s)", (limit, offset))
        rows = cur.fetchall()

        if rows:
            print("\nPaginated contacts:")
            for row in rows:
                print(row)
        else:
            print("No contacts found.")
    except Exception as e:
        print("Error:", e)
    finally:
        cur.close()
        conn.close()


def delete_contact():
    value = input("Enter username or phone to delete: ")

    conn = get_connection()
    cur = conn.cursor()

    try:
        cur.execute("CALL delete_contact_proc(%s)", (value,))
        conn.commit()
        print("Delete procedure executed.")
    except Exception as e:
        conn.rollback()
        print("Error:", e)
    finally:
        cur.close()
        conn.close()


def show_all_contacts():
    conn = get_connection()
    cur = conn.cursor()

    try:
        cur.execute("SELECT id, name, phone FROM phonebook ORDER BY id")
        rows = cur.fetchall()

        if rows:
            print("\nAll contacts:")
            for row in rows:
                print(row)
        else:
            print("Phonebook is empty.")
    except Exception as e:
        print("Error:", e)
    finally:
        cur.close()
        conn.close()


def main():
    while True:
        print("\n===== PRACTICE 8 PHONEBOOK MENU =====")
        print("1. Insert or update one contact (procedure)")
        print("2. Search contacts by pattern (function)")
        print("3. Insert many contacts (procedure)")
        print("4. Show paginated contacts (function)")
        print("5. Delete contact by username or phone (procedure)")
        print("6. Show all contacts")
        print("0. Exit")

        choice = input("Enter your choice: ")

        if choice == "1":
            call_upsert_contact()
        elif choice == "2":
            search_contacts()
        elif choice == "3":
            insert_many_contacts()
        elif choice == "4":
            get_paginated_contacts()
        elif choice == "5":
            delete_contact()
        elif choice == "6":
            show_all_contacts()
        elif choice == "0":
            print("Goodbye!")
            break
        else:
            print("Invalid choice. Try again.")


if __name__ == "__main__":
    main()