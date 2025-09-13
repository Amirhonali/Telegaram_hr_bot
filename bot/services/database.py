import psycopg2


def connect():
    conn = psycopg2.connect(user='postgres', password='4554', host='localhost',
                            database='korzinka_core', port='5432')
    cursor = conn.cursor()
    return conn, cursor


def save(tg_id):

    pass


def korzinka_retrieve():
    conn, cursor = connect()
    cursor.execute('''SELECT * FROM core_korzinka''')
    info = cursor.fetchall()
    print(info)
    return info

def korzinka_btn():
    conn, cursor = connect()
    cursor.execute('''SELECT * FROM core_korzinkabuttons''')
    info = cursor.fetchall()
    print(info)
    return info

def depts_btn():
    conn, cursor = connect()
    cursor.execute('''SELECT * FROM core_dept''')
    info = cursor.fetchall()
    print(info)
    return info

def cities():
    conn, cursor = connect()
    cursor.execute('''SELECT * FROM core_city''')
    info = cursor.fetchall()
    print(info)
    return info

korzinka_retrieve()
print("-----")
korzinka_btn()
print("-----")
depts_btn()





# def save(tg_id, name, bdate, phone, address, isMarried, isStudent,year, eduType, degree, workExperience, uz, ru, en, salary, image):
#     conn, cursor = connect()
#     cursor.execute('''INSERT INTO users (tg_id, name, bdate, phone, address, isMarried, isStudent,
#                                         year, eduType, degree, workExperience, uz, ru, en, salary, image)
#                       VALUES (%s,%s,%s,%s,%s,%s,%s,%s,%s,%s,%s,%s,%s,%s,%s,%s)''', [tg_id, name, bdate, phone, address, isMarried, isStudent,
#                                         year, eduType, degree, workExperience, uz, ru, en, salary, image])
#     conn.commit()






# def save(tg_id, name, bdate, phone, address, isMarried, isStudent,year, eduType, degree, workExperience, uz, ru, en, salary, image):
#     conn, cursor = connect()
#     cursor.execute('''INSERT INTO users (tg_id, name, bdate, phone, address, isMarried, isStudent,
#                                         year, eduType, degree, workExperience, uz, ru, en, salary, image)
#                       VALUES (%s,%s,%s,%s,%s,%s,%s,%s,%s,%s,%s,%s,%s,%s,%s,%s)''', [tg_id, name, bdate, phone, address, isMarried, isStudent,
#                                         year, eduType, degree, workExperience, uz, ru, en, salary, image])
#     conn.commit()