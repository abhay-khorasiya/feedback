import sqlite3

#this make database if not exist

conn = sqlite3.connect('site.db')

cursor = conn.cursor() # for run sql commande

#Query
cursor.execute('''
CREATE TABLE user(
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    NAME TEXT NOT NULL,
    EMAIL TEXT UNIQUE NOT NULL 
);
''')

conn.commit()
conn.close()
