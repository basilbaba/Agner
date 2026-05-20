import mysql.connector
from mysql.connector import Error

# Direct Database Configuration (No .env file needed)
DB_USER = 'argssss'
DB_PASSWORD = 'null'
DB_HOST = 'domain_ome'
DB_NAME = 'agnar'
DB_PORT = 3306

def get_connection():
    """Create and return a database connection"""
    try:
        cnx = mysql.connector.connect(
            user=DB_USER,
            password=DB_PASSWORD,
            host=DB_HOST,
            database=DB_NAME,
            port=DB_PORT
        )
        print("✅ Database connected successfully!")
        return cnx
    except Error as e:
        print(f"❌ Error connecting to MySQL: {e}")
        return None

def select(q):
    """Execute SELECT query"""
    try:
        cnx = get_connection()
        if cnx is None:
            return None
        cur = cnx.cursor(dictionary=True)
        cur.execute(q)
        result = cur.fetchall()
        cur.close()
        cnx.close()
        return result
    except Error as e:
        print(f"❌ Error executing SELECT: {e}")
        return None

def insert(q):
    """Execute INSERT query"""
    try:
        cnx = get_connection()
        if cnx is None:
            return None
        cur = cnx.cursor(dictionary=True)
        cur.execute(q)
        cnx.commit()
        result = cur.lastrowid
        cur.close()
        cnx.close()
        return result
    except Error as e:
        print(f"❌ Error executing INSERT: {e}")
        if cnx:
            cnx.rollback()
        return None

def update(q):
    """Execute UPDATE query"""
    try:
        cnx = get_connection()
        if cnx is None:
            return None
        cur = cnx.cursor(dictionary=True)
        cur.execute(q)
        cnx.commit()
        result = cur.rowcount
        cur.close()
        cnx.close()
        return result
    except Error as e:
        print(f"❌ Error executing UPDATE: {e}")
        if cnx:
            cnx.rollback()
        return None

def delete(q):
    """Execute DELETE query"""
    try:
        cnx = get_connection()
        if cnx is None:
            return None
        cur = cnx.cursor(dictionary=True)
        cur.execute(q)
        cnx.commit()
        result = cur.rowcount
        cur.close()
        cnx.close()
        return result
    except Error as e:
        print(f"❌ Error executing DELETE: {e}")
        if cnx:
            cnx.rollback()
        return None

# Test Connection
if __name__ == '__main__':
    print("Testing database connection...")
    test_cnx = get_connection()
    if test_cnx:
        test_cnx.close()
        print("✅ Connection test passed!")
    else:
        print("❌ Connection test failed!")
