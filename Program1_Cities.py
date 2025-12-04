import sqlite3


def main():
    # Connect to the database.
    conn = sqlite3.connect('cities.db')

    # Get a database cursor.
    cur = conn.cursor()

    # Add the Cities table.
    add_cities_table(cur)

    # Add rows to the Cities table.
    add_cities(cur)

    # Commit the changes.
    conn.commit()

    # Display the cities.
    display_cities(cur)

    # Ask user which order to display cities
    choose_display_cities(cur)

    # Close the connection.
    conn.close()


# The add_cities_table adds the Cities table to the database.
def add_cities_table(cur):
    # If the table already exists, drop it.
    cur.execute('DROP TABLE IF EXISTS Cities')

    # Create the table.
    cur.execute('''CREATE TABLE Cities (CityID INTEGER PRIMARY KEY NOT NULL,
                                        CityName TEXT,
                                        Population REAL)''')


# The add_cities function adds 20 rows to the Cities table.
def add_cities(cur):
    cities_pop = [(1, 'Tokyo', 38001000),
                  (2, 'Delhi', 25703168),
                  (3, 'Shanghai', 23740778),
                  (4, 'Sao Paulo', 21066245),
                  (5, 'Mumbai', 21042538),
                  (6, 'Mexico City', 20998543),
                  (7, 'Beijing', 20383994),
                  (8, 'Osaka', 20237645),
                  (9, 'Cairo', 18771769),
                  (10, 'New York', 18593220),
                  (11, 'Dhaka', 17598228),
                  (12, 'Karachi', 16617644),
                  (13, 'Buenos Aires', 15180176),
                  (14, 'Kolkata', 14864919),
                  (15, 'Istanbul', 14163989),
                  (16, 'Chongqing', 13331579),
                  (17, 'Lagos', 13122829),
                  (18, 'Manila', 12946263),
                  (19, 'Rio de Janeiro', 12902306),
                  (20, 'Guangzhou', 12458130)]

    for row in cities_pop:
        cur.execute('''INSERT INTO Cities (CityID, CityName, Population)
                       VALUES (?, ?, ?)''', (row[0], row[1], row[2]))


# The display_cities function displays the contents of
# the Cities table.
def display_cities(cur):
    print('Contents of cities.db/Cities table:')
    cur.execute('SELECT * FROM Cities')
    results = cur.fetchall()
    for row in results:
        print(f'{row[0]:<3}{row[1]:20}{row[2]:,.0f}')

def print_city_table(rows):
    for city in rows:
        city_id, name, population = city
        print(f'{name:<20} {population:,.0f}')


# Specific display function
def choose_display_cities(cur):
    while True:
        print('\nHow would you like to display the cities?\n'
              '1. Display cities sorted by population (ascending)\n'
              '2. Display cities sorted by population (descending)\n'
              '3. Display cities sorted by name\n'
              '4. Display total population of all cities\n'
              '5. Display average population of all cities\n'
              '6. Display city with the highest population\n'
              '7. Display city with the lowest population')

        display_choice = input('Enter the number of the choice you would like to display,\n'
                               'or any other key to quit: ')

        if display_choice == '1':
            cur.execute("SELECT * FROM Cities ORDER BY Population ASC")
            print_city_table(cur.fetchall())
            print('Cities sorted by population ascending shown above.\n')

        elif display_choice == '2':
            cur.execute("SELECT * FROM Cities ORDER BY Population DESC")
            print_city_table(cur.fetchall())
            print('Cities sorted by population descending shown above.\n')

        elif display_choice == '3':
            cur.execute("SELECT * FROM Cities ORDER BY CityName ASC")
            print_city_table(cur.fetchall())
            print('Cities sorted by name shown above.\n')

        elif display_choice == '4':
            cur.execute("SELECT SUM(Population) FROM Cities")
            total = cur.fetchone()[0]
            print(f'Total population of all cities: {total:,.0f}')
            print('Total population of all cities shown above.\n')

        elif display_choice == '5':
            cur.execute("SELECT AVG(Population) FROM Cities")
            average = cur.fetchone()[0]
            print(f'Average population of all cities: {average:,.0f}')
            print('Average population of all cities shown above.\n')

        elif display_choice == '6':
            cur.execute("SELECT * FROM Cities ORDER BY Population DESC LIMIT 1")
            highest = cur.fetchone()
            print(f'City with the highest population: {highest}')
            print('City with the highest population shown above.\n')

        elif display_choice == '7':
            cur.execute("SELECT * FROM Cities ORDER BY Population ASC LIMIT 1")
            lowest = cur.fetchone()
            print(f'City with the lowest population: {lowest}')
            print('City with the lowest population shown above.\n')

        else:
            break



# Execute the main function.
if __name__ == '__main__':
    main()