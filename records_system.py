"""Records Management System
Simple CLI to manage records using SQLite.
Commands:
- init : initialize database
- add : add a record
- list : list records
- search <term> : search by title or owner
- delete <id> : delete by id
- exit : quit
"""
import sqlite3
from pathlib import Path

DB = Path(__file__).parent / 'records.db'

def get_conn():
    conn = sqlite3.connect(DB)
    return conn

def init_db():
    conn = get_conn()
    c = conn.cursor()
    c.execute('''
    CREATE TABLE IF NOT EXISTS records (
        id INTEGER PRIMARY KEY AUTOINCREMENT,
        title TEXT NOT NULL,
        owner TEXT NOT NULL,
        department TEXT,
        created_at TEXT
    )
    ''')
    conn.commit()
    conn.close()
    print('Database initialized at', DB)

def add_record(title, owner, department='Records', created_at='2025-03-01'):
    conn = get_conn()
    c = conn.cursor()
    c.execute('INSERT INTO records (title, owner, department, created_at) VALUES (?, ?, ?, ?)',
              (title, owner, department, created_at))
    conn.commit()
    conn.close()
    print('Record added.')

def list_records():
    conn = get_conn()
    c = conn.cursor()
    c.execute('SELECT id, title, owner, department, created_at FROM records ORDER BY id DESC')
    rows = c.fetchall()
    conn.close()
    if not rows:
        print('No records found.')
        return
    for r in rows:
        print(r)

def search_records(term):
    conn = get_conn()
    c = conn.cursor()
    like = f'%{term}%'
    c.execute('SELECT id, title, owner, department, created_at FROM records WHERE title LIKE ? OR owner LIKE ?',
              (like, like))
    rows = c.fetchall()
    conn.close()
    if not rows:
        print('No matches.')
        return
    for r in rows:
        print(r)

def delete_record(id_):
    conn = get_conn()
    c = conn.cursor()
    c.execute('DELETE FROM records WHERE id = ?', (id_,))
    conn.commit()
    conn.close()
    print('Deleted (if existed).')

def repl():
    print('Records Management System - CLI (type "help" for commands)')
    while True:
        cmd = input('> ').strip()
        if not cmd:
            continue
        parts = cmd.split()
        if parts[0] == 'help':
            print('Commands: init, add, list, search <term>, delete <id>, exit')
        elif parts[0] == 'init':
            init_db()
        elif parts[0] == 'add':
            title = input('Title: ')
            owner = input('Owner: ')
            dept = input('Department (optional): ') or 'Records'
            add_record(title, owner, dept)
        elif parts[0] == 'list':
            list_records()
        elif parts[0] == 'search':
            if len(parts) < 2:
                print('Usage: search <term>')
            else:
                search_records(' '.join(parts[1:]))
        elif parts[0] == 'delete':
            if len(parts) < 2:
                print('Usage: delete <id>')
            else:
                delete_record(parts[1])
        elif parts[0] == 'exit':
            print('Goodbye.')
            break
        else:
            print('Unknown command. Type "help".')

if __name__ == '__main__':
    # Ensure DB exists with sample data
    init_db()
    # add a sample record for demo
    add_record('Student Attachment Report', 'Anisha W. Warigia', 'Records', '2025-02-14')
    repl()
