# 1 - masala

# def satr(faylname='data.txt'):
#     with open(faylname, 'r') as fayl:
#         for satr in fayl:
#             yield satr.strip()


# satrlar = satr('data.txt')

# print(next(satrlar))
# print(next(satrlar))
# print(next(satrlar))


# 2 - masala
# with open('number.txt', 'w') as fayl:
#     fayl.write('3 8 5 10 7')

# def juftlar(falyname='number.txt'):
#     with open(falyname, 'r') as fayl:
#         for i in fayl:
#             sonlar = i.split()
#             for son in sonlar:
#                 raqam = int(son)
#                 if raqam % 2 == 0:
#                     yield raqam
            


# juft = juftlar('number.txt')


# print(next(juft))
# print(next(juft))



# 3 - masala


# def uzun_satr(faylname='data.txt'):
#     with open(faylname, 'r') as fayl:
#         for satr in fayl:
#             sozlar = satr.split()
#             for i in sozlar:
#                 if len(i) > 5:
#                     yield i


# generator = uzun_satr('data.txt')


# for qator in generator:
#     print(qator)

# 4 - masala


# def kvadratlar(faylname='nums.txt'):
#     with open(faylname, 'r') as fayl:
#         for satr in fayl:
            
#             sonlar_royxati = satr.split()
            
#             for son in sonlar_royxati:
#                 raqam = int(son)   
#                 yield raqam ** 2


# generator = kvadratlar('nums.txt')


# for kvadrat in generator:
#     print(kvadrat)


# 5 - masala

# def sozlarni_qaytar(faylname='words.txt'):
#     with open(faylname, 'r') as fayl:
#         for satr in fayl:
#             sozlar_royxati = satr.split()
#             for soz in sozlar_royxati:
#                 yield soz


# generator = sozlarni_qaytar('words.txt')


# for soz in generator:
#     print(soz, end=" ")



# 6 - masala

# import psycopg2

# def user_names_generator():
#     conn = psycopg2.connect(
#         dbname="lesson1", user="postgres", password="password", host="localhost", port="5432"
#     )
#     cur = conn.cursor()
    
#     cur.execute("SELECT name FROM users;")
#     result = cur.fetchall()
    
#     cur.close()
#     conn.close()
    
    
#     for row in result:
#         yield row[0]


# names = user_names_generator()
# for name in names:
#     print(name)


# # 7 - masala


# import psycopg2

# def expensive_products_generator():
#     conn = psycopg2.connect(
#         dbname="lesson1", user="postgres", password="password", host="localhost", port="5432"
#     )
#     cur = conn.cursor()

#     cur.execute("SELECT id, name, price FROM products WHERE price > 10000;")
#     result = cur.fetchall()
    
#     cur.close()
#     conn.close()
    
#     for row in result:
#         yield row


# products = expensive_products_generator()
# for product in products:
#     print(product)


# 8 - masala

# import psycopg2

# def emails_generator():
#     conn = psycopg2.connect(
#         dbname="lesson1", user="postgres", password="password", host="localhost", port="5432"
#     )
#     cur = conn.cursor()
    
#     cur.execute("SELECT email FROM users;")
#     result = cur.fetchall()
    
#     cur.close()
#     conn.close()
    
#     for row in result:
#         yield row[0]

# # Ishlatilishi:
# emails = emails_generator()
# for email in emails:
#     print(email)


# 9 - masala
import psycopg2


def users_generator():
    conn = psycopg2.connect(
        dbname="lesson1",
        user="postgres",
        password="password",
        host="localhost",
        port="5432"
    )

    cur = conn.cursor()


    cur.execute("SELECT name FROM users;")
    result = cur.fetchall()

    cur.close()
    conn.close()


    for row in result:

        yield row[0] 


def get_longest_name():
    generator = users_generator() 
    
    longest_name = ""
    for name in generator:

        if name and len(name) > len(longest_name):
            longest_name = name
            
    return longest_name


print("Eng uzun ism:", get_longest_name())




# 10 - masala

import psycopg2

def pagination_generator(start, limit):
    conn = psycopg2.connect(
        dbname="lesson1", user="postgres", password="password", host="localhost", port="5432"
    )
    cur = conn.cursor()
    
    
    cur.execute(
        "SELECT * FROM products ORDER BY id OFFSET %s LIMIT %s;",
        (start, limit)
    )
    result = cur.fetchall()
    
    cur.close()
    conn.close()
    
    yield result


start = 0
limit = 5

for i in range(3):
    page_gen = pagination_generator(start, limit)
    
    print(f"--- Sahifa (Start: {start}) ---")
    
    
    sahifa_mahsulotlari = next(page_gen) 
    
    for mahsulot in sahifa_mahsulotlari:
        print(mahsulot)
        
    start += limit