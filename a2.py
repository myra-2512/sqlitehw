import sqlite3

database='basketball.sqlite'

conn=sqlite3.connect(database)
print('Opened database successfully')

import pandas as pd
tables=pd.read_sql("""SELECT *
                   FROM sqlite_master
WHERE type='table';""", conn)

print(tables)

table=pd.read_sql("""SELECT *
                  FROM Team;""", conn)

print(table)

name=pd.read_sql("""SELECT *
                 FROM Team
WHERE city LIKE 'Los%';""", conn)

print(name)

name2=pd.read_sql("""SELECT *
                    FROM Team
                    WHERE year_founded >1975
                    GROUP BY year_founded;""", conn)

print(name2)

name3=pd.read_sql("""SELECT *
                    FROM Team
                  ORDER BY nickname DESC;""", conn)

print(name3)    

name4=pd.read_sql("""SELECT DISTINCT state
                    FROM Team
                    WHERE state IS NOT NULL;""", conn)

print(name4)