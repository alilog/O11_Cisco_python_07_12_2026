'''
About Sqlite

SQLite is a C-language library that implements a small, fast, self-contained, high-reliability, full-featured, SQL database engine. 
We use sql queries to interact with the database using standard SQL syntax.
Is included in the standard Python library, so you don't need to install any additional packages to use it.
'''

def retrieve_employees(cursor):
    retrieved_employees = cursor.execute('SELECT * FROM Employee').fetchall()
    for emp in retrieved_employees:
        print(emp)

# step 1 Import sqlite3 module
import sqlite3


def Create_Employees(cursor, employees):

    # step 6 insert the employee records into the table
    cursor.executemany('INSERT INTO Employee (emp_id, emp_name, emp_dept) VALUES (?, ?, ?)', employees)
    new_employee = (4, "David", 104)
    cursor.execute('INSERT INTO Employee (emp_id, emp_name, emp_dept) VALUES (?, ?, ?)', new_employee)
    new_id, new_name, new_dept = 5, "Eve", 105
    cursor.execute('INSERT INTO Employee (emp_id, emp_name, emp_dept) VALUES (?, ?, ?)', (new_id, new_name, new_dept))
    new_id, new_name, new_dept = 6, "Frank", 106
    cursor.execute(f'INSERT INTO Employee (emp_id, emp_name, emp_dept) VALUES ({new_id}, "{new_name}", {new_dept})')
    conn.commit()




if __name__ == "__main__":

    # step 2 create a db in memory
    conn = sqlite3.connect(":memory:")
    # step 3 create a cursor object for executing SQL queries
    cursor = conn.cursor()

    
    # step 4 create a table
    cursor.execute('''
    CREATE TABLE Employee (
        emp_id INTEGER PRIMARY KEY,
        emp_name TEXT,
        emp_dept INTEGER
    )''')

    # step 5 commit the changes
    conn.commit()

    # create a few employee records in a list
    employees = [
        (1, "Alice", 101),
        (2, "Bob", 102),
        (3, "Charlie", 103)
    ]
    Create_Employees(cursor, employees)

    retrieve_employees(cursor)

    conn.close()
