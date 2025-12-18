# Insert, update, delete

import mysql.connector

update_query = "update country set Name='Ariba' where Code='ABW';"

try:
    con = mysql.connector.connect(host="localhost", port=3306, user="root",passwd="root",database="world")
    curs = con.cursor() # create cursor
    curs.execute("select * from country") # execute query through cursor
    for row in curs:
        print(row[0], row[1], row[2])
    # con.commit() # commit transaction
    con.close()
except:
    print("Connection Unsuccessful")

