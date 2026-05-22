from flask import Flask, jsonify
from datetime import datetime

app = Flask(__name__)

books_list = [{'id': 1, 'title': 'sample_1', 'price': 30.00, 'rating': 3, 'time_stamp': datetime.now().strftime("%m/%d/%y %I:%M %p")},
                  {'id': 2, 'title': 'sample_2', 'price': 25.00, 'rating': 4, 'time_stamp': datetime.now().strftime("%m/%d/%y %I:%M %p")},
                  {'id': 3, 'title': 'sample_1', 'price': 30.00, 'rating': 3, 'time_stamp': datetime.now().strftime("%m/%d/%y %I:%M %p")}]

@app.route('/')
def home():
    my_data = {"message": "welcome", "version": "1.0", "endpoints": ["/", "/books", "/books/<id>"]}
    return jsonify(my_data)

@app.route('/books')
def all_books():
    book_count = len(books_list)
    books_list_and_count = {'books': books_list, 'counts': book_count}

    return jsonify(books_list_and_count)

@app.route('/books/<id>')
def single_book(id):
    convert_id = int(id)
    for book in books_list:
        if book['id'] == convert_id:
            result = {'id': book['id'], 'title': book['title'], 'price': book['price'], 'rating': book['rating'], 'time_stamp': book['time_stamp']}
            return jsonify(result)
    not_found = {'not_found': 'Book ID not found.'}
    return jsonify(not_found), 404

if __name__ == "__main__":
    app.run()