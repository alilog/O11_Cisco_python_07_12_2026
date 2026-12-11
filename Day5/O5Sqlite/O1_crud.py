
import sqlite3

def retrieve_employees(cursor):
    retrieved_employees = cursor.execute('SELECT * FROM Employee').fetchall()
    for emp in retrieved_employees:
        print(emp)


# lets break this into create_many and create_one functions
def create_many_employees(cursor, employees):
    cursor.executemany('INSERT INTO Employee (emp_id, emp_name, emp_dept) VALUES (?, ?, ?)', employees)

def create_one_employee(cursor, emp_id, emp_name, emp_dept):
    cursor.execute('INSERT INTO Employee (emp_id, emp_name, emp_dept) VALUES (?, ?, ?)', (emp_id, emp_name, emp_dept))


def create_table(cursor):
    cursor.execute('''
    CREATE TABLE Employee (
        emp_id INTEGER PRIMARY KEY,
        emp_name TEXT,
        emp_dept INTEGER
    )''')
    cursor.connection.commit()


def create_connection(db_name):
    conn = sqlite3.connect(db_name)
    cursor = conn.cursor()
    return conn, cursor


if __name__ == "__main__":

    # step 2 create a db physically
    conn, cursor = create_connection("employee_cisco_bang_hyd.db")

    
    # step 4 create a table
    create_table(cursor)

    # create a few employee records in a list
    employees = [
        (1, "Alice", 101),
        (2, "Bob", 102),
        (3, "Charlie", 103)
    ]
    create_many_employees(cursor, employees)
    create_one_employee(cursor, 4, "David", 104)
    create_one_employee(cursor, 5, "Eve", 105)
    create_one_employee(cursor, 6, "Frank", 106)
    conn.commit()

    retrieve_employees(cursor)

    conn.close()
