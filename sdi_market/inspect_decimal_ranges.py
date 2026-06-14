import sqlite3
conn = sqlite3.connect('db.sqlite3')
cur = conn.cursor()
print('Checking transaction amounts exceeding 99999999.99')
cur.execute("SELECT id, amount, type, sender_id, receiver_id FROM marketplace_transaction WHERE CAST(amount AS REAL) > 99999999.99")
for row in cur.fetchall():
    print('TX too big:', row)
print('Checking order totals exceeding 99999999.99')
cur.execute("SELECT id, total_amount FROM marketplace_order WHERE CAST(total_amount AS REAL) > 99999999.99")
for row in cur.fetchall():
    print('Order too big:', row)
print('Checking order item price_ht exceeding 99999999.99')
cur.execute("SELECT id, price_ht FROM marketplace_orderitem WHERE CAST(price_ht AS REAL) > 99999999.99")
for row in cur.fetchall():
    print('OrderItem too big:', row)
print('Checking wallet balances exceeding 99999999.99')
cur.execute("SELECT id, balance FROM marketplace_wallet WHERE CAST(balance AS REAL) > 99999999.99")
for row in cur.fetchall():
    print('Wallet too big:', row)
conn.close()
