import sqlite3
import fastapi
import uvicorn

app = fastapi.FastAPI()


def create_connection(db_name):
    conn = sqlite3.connect(db_name)
    cursor = conn.cursor()
    return conn, cursor

@app.get("/employees")
def get_employees():
    conn, cursor = create_connection("employee_cisco_bang_hyd.db")
    employees = cursor.execute('SELECT * FROM Employee').fetchall()
    conn.close()
    return employees

# get employee by id
@app.get("/employees/{emp_id}")
def get_employee(emp_id: int):
    conn, cursor = create_connection("employee_cisco_bang_hyd.db")
    employee = cursor.execute('SELECT * FROM Employee WHERE emp_id = ?', (emp_id,)).fetchone()
    conn.close()
    return employee

if __name__ == "__main__":
    uvicorn.run(app, host="0.0.0.0", port=8000)