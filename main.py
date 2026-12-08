import sqlite3
from datetime import datetime as dt
import kivy
from kivy.app import App
from kivy.uix.label import Label

# con = sqlite3.connect("water_data.db")
# cur = con.cursor()
# cur.execute("CREATE TABLE data(id INTEGER PRIMARY KEY AUTOINCREMENT, date, litre, hour)")
# con.commit()

def add_new_row():
    get_now = dt.now()
    curr_day = str(get_now.date())
    curr_time = str(get_now.time().strftime("%H:%M:%S"))

    con = sqlite3.connect("water_data.db")
    cur = con.cursor()
    
    data_format = [None, curr_day, 1, curr_time]
    cur.execute("INSERT INTO data VALUES (?,?,?,?)", data_format)

    con.commit()
    con.close()

def read_day(): 
    get_now = dt.now()
    curr_day = get_now.date()

    con = sqlite3.connect("water_data.db")
    cur = con.cursor()

    cur.execute("""SELECT hour FROM data WHERE date="{date}" """.format(date=curr_day))
    hours_list = [row[0] for row in cur] # these things save in tuples so ou have to grab the first object and iterate from there
    res = cur.execute("""SELECT SUM(litre) FROM data WHERE date="{date}" """.format(date=curr_day))
    litres_int = int(res.fetchone()[0]) # was a tuple like (3,) so I grabbed the first (and only) element and turned it into an integer
    con.close()
    return str(curr_day), litres_int, hours_list # returns a tuple, first being the num of litres and another a list of hours

def read_file():
    con = sqlite3.connect("water_data.db")
    cur = con.cursor()
    res = cur.execute("SELECT * FROM data")
    ret = res.fetchall()
    con.close()
    return ret

def del_row():
    con = sqlite3.connect("water_data.db")
    cur = con.cursor()
    cur.execute("DELETE FROM data")
    con.commit()
    con.close()


"""
Will make definite app version of the program. Using Kivy
"""
