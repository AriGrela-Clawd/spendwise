from .database import get_conn
def add_item(name, category='general'):
    conn = get_conn()
    c = conn.cursor()
    import datetime
    c.execute('INSERT INTO items (name, category, created_at) VALUES (?,?,?)',
              (name, category, datetime.datetime.now().isoformat()))
    iid = c.lastrowid
    conn.commit()
    conn.close()
    return iid
def list_items(category=None):
    conn = get_conn()
    c = conn.cursor()
    if category:
        c.execute("SELECT * FROM items WHERE category=? ORDER BY created_at DESC", (category,))
    else:
        c.execute("SELECT * FROM items ORDER BY created_at DESC")
    items = c.fetchall()
    conn.close()
    return items
def delete_item(item_id):
    conn = get_conn()
    c = conn.cursor()
    c.execute("DELETE FROM items WHERE id=?", (item_id,))
    conn.commit()
    conn.close()
