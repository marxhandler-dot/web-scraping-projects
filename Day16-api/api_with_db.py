from flask import Flask, jsonify, request
import sqlite3
from datetime import datetime

app = Flask(__name__)


def db_connect():
    connection = sqlite3.connect("price_tracker.db")
    connection.row_factory = sqlite3.Row
    return connection

    
@app.route('/api/books')
def book_ep():
    connection = db_connect()
    cursor = connection.cursor()
    query = 'SELECT * FROM products_table JOIN price_history_table ON products_table.id = price_history_table.product_id'
    conditions = []
    params = []
    limit = request.args.get('limit', type=int)
    min_price = request.args.get('min_price', type=float)
    max_price = request.args.get('max_price', type=float)

    if min_price is not None:
        prepared_statefrag_min = 'price >= ?'
        conditions.append(prepared_statefrag_min)
        params.append(min_price)
    
    if max_price is not None:
        prepared_statefrag_max = 'price <= ?'
        conditions.append(prepared_statefrag_max)
        params.append(max_price)
    
    if conditions:
        query += " WHERE " + " AND ".join(conditions)

    if limit is not None:
        query += " LIMIT ? "
        params.append(limit)

    cursor.execute(query, params)
    books_result = cursor.fetchall()
    books_count = len(books_result)
    books_list = []
    for books in books_result:
        results = {'title': books['name'], 'url': books['url'], 'price': books['price'], 'time_stamp': books['time_stamp']}
        books_list.append(results)
    books_and_count = {'books': books_list, 'count': books_count}
    connection.close()
    return jsonify(books_and_count)

@app.route('/api/books/<int:id>')
def single_book_ep(id):
    connection = db_connect()
    cursor = connection.cursor()
    cursor.execute("SELECT * FROM products_table JOIN price_history_table ON products_table.id = price_history_table.product_id WHERE product_id = ?", (id,))
    books_table = cursor.fetchone()
    if books_table is not None:
        result = {'title': books_table['name'], 'url': books_table['url'], 'price': books_table['price'], 'time_stamp': books_table['time_stamp']}
        return jsonify(result)
    else:
        not_found = {'not_found': 'Book ID not found.'}
        return jsonify(not_found), 404

@app.route('/api/stats')
def stats_ep():
    connection = db_connect()
    cursor = connection.cursor()
    cursor.execute("SELECT COUNT (*), AVG(price), MIN(price), MAX(price) FROM products_table JOIN price_history_table ON products_table.id = price_history_table.product_id")
    stat_result = cursor.fetchone()
    results = {"total_books": stat_result[0],
               "average_price": round(stat_result[1], 2),
               "minimum_price": stat_result[2],
               "maximum_price": stat_result[3]
               }
    connection.close()
    return jsonify(results)

if __name__ == "__main__":
    app.run()