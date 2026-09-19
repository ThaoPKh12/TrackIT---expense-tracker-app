import sqlite3
#to create a connecton with sqlite 3 as it is running on SQL not python.
connecting = sqlite3.connect("trackit.db")

#open the file as a file object and allow read permission 
with open("trackit_dtb.sql", "r") as file:
    contents = file.read()

#create a cursor to connect, execute, fetch and run sqlite 3 on here.
cursor = connecting.cursor()
cursor.executescript(contents)

#commit changes ~ Git and close the connection when finished.
connecting.commit()
connecting.close()