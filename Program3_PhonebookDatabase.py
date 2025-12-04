import sqlite3


def main():
    # Connect to the database.
    conn = sqlite3.connect('phonebook.db')

    # Get a database cursor.
    cur = conn.cursor()

    # Add the Phonebook table.
    add_phonebook_table(cur)

    # Add rows to the Phonebook table.
    add_phonebook(cur)

    # Commit the changes.
    conn.commit()

    # Display the phonebook.
    display_phonebook(cur)

    # Close the connection.
    conn.close()


# The add_phonebook_table adds the Phonebook table to the database.
def add_phonebook_table(cur):
    # If the table already exists, drop it.
    cur.execute('DROP TABLE IF EXISTS Cities')

    # Create the table.
    cur.execute('''CREATE TABLE Phonebook (Name TEXT PRIMARY KEY NOT NULL,
                                        Number TEXT)''')


# The add_phonebook function adds rows to the Phonebook table.
def add_phonebook(cur):
    phonebook_number = [('Matthew', 1963260712),
                  ('Mark', 2074562418),
                  ('Luke', 3894831507),
                  ('John', 4731890632)]

    for row in phonebook_number:
        cur.execute('''INSERT INTO Phonebook VALUES (?, ?)''', row)


# The display_phonebook function displays the contents of
# the Phonebook table.
def display_phonebook(cur):
    print('Contents of phonebook.db/Phonebook table:')
    cur.execute('SELECT * FROM Phonebook')
    results = cur.fetchall()
    for row in results:
        print(f'{row[0]:<20}{row[1]}')



# Execute the main function.
if __name__ == '__main__':
    main()