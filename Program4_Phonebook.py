import sqlite3

MIN_CHOICE = 1
MAX_CHOICE = 5
CREATE = 1
READ = 2
UPDATE = 3
DELETE = 4
EXIT = 5

def main():

    choice = 0
    display_menu()
    while choice != EXIT:
        choice = get_menu_choice()
        if choice == CREATE:
            create()
        if choice == READ:
            read()
        if choice == UPDATE:
            update()
        if choice == DELETE:
            delete()

def display_menu():
    print("---Phonebook Menu---")
    print("1. Create a new phone number\n"
          "2. Read a phone number\n"
          "3. Update a phone number\n"
          "4. Delete a phone number\n"
          "5. Exit")

def get_menu_choice():
    choice = int(input("Enter your choice: "))

    if choice < MIN_CHOICE or choice > MAX_CHOICE:
        print("Enter a valid choice.")
        choice = int(input("Enter your choice: "))

    return choice

def create():
    name = input("Enter name associated with phone number: ")
    number = input("Enter phone number: ")
    conn = None
    try:
        conn = sqlite3.connect('phonebook.db')
        cur = conn.cursor()
        cur.execute("INSERT INTO phonebook (name, number) VALUES (?, ?)", (name, number))
        conn.commit()
    except sqlite3.Error as err:
        print("Database Error:", err)
    finally:
        if conn != None:
            conn.close()

def read():
    name = input("Enter name associated with phone number you are looking for: ")
    conn = None
    try:
        conn = sqlite3.connect('phonebook.db')
        cur = conn.cursor()
        cur.execute("SELECT * FROM phonebook WHERE name = ?", (name,))
        results = cur.fetchall()
        for row in results:
            print(f"Name: {row[0]}, Number: {row[1]}")
    except sqlite3.Error as err:
        print("Database Error:", err)
    finally:
        if conn != None:
            conn.close()

def update():
    read()
    name = input("Enter the name associated with phone number you would like to change: ")
    number = input("Enter the new phone number: ")
    conn = None
    try:
        conn = sqlite3.connect('phonebook.db')
        cur = conn.cursor()
        cur.execute("UPDATE phonebook SET number = ? WHERE name = ?", (number, name))
        conn.commit()
    except sqlite3.Error as err:
        print("Database Error:", err)
    finally:
        if conn != None:
            conn.close()

def delete():
    read()
    name = input("Enter the name you would like to delete: ")
    sure = input("Are you sure you want to delete this name and number? (y/n): ")
    if sure.lower() == "y":
        conn = None
        try:
            conn = sqlite3.connect('phonebook.db')
            cur = conn.cursor()
            cur.execute("DELETE FROM phonebook WHERE name = ?", (name,))
            conn.commit()
            num_deleted = cur.rowcount
            #return num_deleted
            print("Deleted {} row(s)".format(num_deleted))
        except sqlite3.Error as err:
            print("Database Error:", err)
        finally:
            if conn != None:
                conn.close()


if __name__ == "__main__":
    main()