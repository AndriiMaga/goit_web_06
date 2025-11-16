from connect_db import make_connection, database

def init_db(sql_file):
    with make_connection(database) as conn:
        c = conn.cursor()

        with open(sql_file, "r", encoding="utf-8") as f:
            sql = f.read()

        c.executescript(sql)


if __name__ == "__main__":
    init_db("create_db.sql")
