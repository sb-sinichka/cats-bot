import sqlite3

from config import DATABASE


class DB_Manager:
    def __init__(self, database):
        self.database = database

    def create_tables(self):
        conn = sqlite3.connect(self.database)
        with conn:
            conn.execute("""CREATE TABLE IF NOT EXISTS cats(
                          id INTEGER PRIMARY KEY,
                          breed TEXT NOT NULL,
                          place INTEGER NOT NULL
                        )""")

            conn.commit()

    def __executemany(self, sql, data):
        conn = sqlite3.connect(self.database)
        with conn:
            conn.executemany(sql, data)
            conn.commit()

    def __select_data(self, sql, data=()):
        conn = sqlite3.connect(self.database)
        with conn:
            cur = conn.cursor()
            cur.execute(sql, data)
            return cur.fetchall()

    def add(self,breed,place):
        return self.__executemany('INSERT INTO cats(breed, place) VALUES(?,?)', [(breed,place)])

    def top(self,n=10):
        return self.__select_data('SELECT breed FROM cats ORDER BY place LIMIT ?',(n,))

    def find(self,text):
        for breed,place in self.__select_data('SELECT breed, place FROM cats'):
            if breed.lower() == text.lower():
                return place
        return None    
    



if __name__ == "__main__":
    manager = DB_Manager(DATABASE)
    manager.create_tables()
    # manager.add('бенгальская', 1)
    # manager.add('вислоухая', 2)
    # manager.add('сиамская', 3)
    # print(manager.top())
    # print(manager.find('БЕНГАЛьскАЯ'))
