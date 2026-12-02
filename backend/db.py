import mysql.connector

DB_CONFIG = {
    "host":"localhost",
    "port":8563,
    "user":"admin",
    "password":"1234",
    "database":"loverseny",
    }

def executeAndFetch(command):
    mydb = mysql.connector.connect(**DB_CONFIG)
    mycursor = mydb.cursor(dictionary=True)
    mycursor.execute(str(command))
    return mycursor.fetchall()
