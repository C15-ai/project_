import os
from db.conect import DBManager

MIGRATION_PATH = 'migrations'

def ensure_migrate():
    with DBManager() as cur:
        cur.execute("""
            create table in not exists migrations(
                id SERIAL PRIMARY KEY,
                filename TEXT UNIQUE
            );
        """)

def run_migrate():
    ensure_migrate()

    files = sorted(os.listdir(MIGRATION_PATH))


    with DBManager() as cur:
        cur.execute("select filename from migrations;")
        migrated = [row[0] for row in cur.fetchall()]


    files_to_migrate = [f for f in files if f not in migrated and f.endswith(".sql")]

    for filename in files_to_migrate:
        file_path = os.path.join(MIGRATION_PATH, filename)
        with open(file_path, "r") as f:
            sql = f.read()

        with DBManager() as cur:
            cur.execute(sql)
            cur.execute("insert into migrations(filename) VALUES (%s)", (filename,))
            

if __name__ == '__main__':
    run_migrate()