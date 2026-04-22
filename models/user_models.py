def get_all_users(mysql):
    cur = mysql.connection.cursor()
    cur.execute("SELECT * FROM users")
    data = cur.fetchall()
    cur.close()
    return data

def add_user(mysql, name, email):
    cur = mysql.connection.cursor()
    cur.execute("INSERT INTO users(name, email) VALUES(%s, %s)", (name, email))
    mysql.connection.commit()
    cur.close()