from flask import Flask, jsonify, request
from book_scraper import main_scraper
import sqlite3
from api_with_db import db_connect
from price_tracker_db import save_price_history, add_product
from datetime import datetime
import time

app = Flask(__name__)

@app.route('/api/scrape', methods=['POST'])
def api_scrape():
    connection = db_connect()
    pages = request.args.get('pages', default = 5, type=int)
    start_time = time.time()
    books_scraped = main_scraper(pages)
    for book in books_scraped:
        prod_id = add_product(connection, book['name'], book['url'], book['time_stamp'])
        save_price_history(connection, prod_id, book['price'], book['time_stamp'])
    end_time = time.time()
    total_time = end_time - start_time
    results = {
        "status": "success",
        "books_scraped": len(books_scraped),
        "pages": pages,
        "time_taken": total_time,
        "message": f"{len(books_scraped)} books added to database."
    }
    connection.close()
    return jsonify(results)

@app.route('/api/books/search')
def api_search():
    try:
        connection = db_connect()
        cursor = connection.cursor()
        search_term = request.args.get('title')
        formatted_term = f"%{search_term}%"
        cursor.execute("SELECT * FROM products_table JOIN price_history_table ON products_table.id = price_history_table.product_id WHERE name LIKE ?", (formatted_term,))
        books_result = cursor.fetchall()
        books_list = []
        for books in books_result:
            results = {"title": books['name'], "url": books['url'], "price": books['price'], "time_stamp": books['time_stamp']}
            books_list.append(results)
        if books_list:
            final_results = {"books": books_list}
            return jsonify(final_results)
        else:
            not_found = {'not_found': 'Book not found.'}
            return jsonify(not_found), 404   
    except sqlite3.Error as e:
        print(f"Database error: {e}")
        error = {"server_error": "Server Error"}
        connection.rollback()
        return jsonify(error), 500 
    finally:
        connection.close()

@app.route('/api/books', methods=['POST'])
def add_book():
    try:
        connection = db_connect()
        data = request.get_json()
        if data is not None:
            title = data.get('title')
            prod_id = add_product(connection, title, data['url'], data['time_stamp'])
            save_price_history(connection, prod_id, data['price'], data['time_stamp'])
        else:
            return {'error': 'Title is required'}, 404
        
        response = {"title": title,
                    "url": data['url'],
                    "price": data['price'],
                    "time_stamp": data['time_stamp']}
        message = {"message": f"{title} has been sucessfully saved to the database."}  
        feed_back = {"response": response, "message": message}
        return jsonify(feed_back), 201
    
    except sqlite3.Error as e:
        print(f"Database error: {e}")
        error = {"server_error": "Server Error"}
        connection.rollback()
        return jsonify(error), 500
    finally:
        connection.close()

@app.route('/api/books/cheapest')
def cheap_book():
    try:
        connection = db_connect()
        cursor = connection.cursor()
        limit = request.args.get('limit', default=1, type=int)
        cursor.execute("SELECT products_table.id, products_table.name, MIN(price) FROM products_table JOIN price_history_table ON products_table.id = price_history_table.product_id GROUP BY products_table.id ORDER BY MIN(price) ASC LIMIT ?", (limit,))
        data_res = cursor.fetchall()
        book_results = []
        for data in data_res:
            results = {"id": data['id'], "title": data['name'], "price": data['MIN(price)']}
            book_results.append(results)
        final_results = {"books": book_results, "count": len(book_results)}
        return jsonify(final_results)
    except sqlite3.Error as e:
        print(f"Database error: {e}")
        error = {"server_error": "Server Error"}
        connection.rollback()
        return jsonify(error), 500
    finally:
        connection.close()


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
               "maximum_price": stat_result[3],
               "last_scrape": datetime.now().strftime("%m/%d/%y %I:%M %p")
               }
    connection.close()
    return jsonify(results)

if __name__ == "__main__":
    app.run()