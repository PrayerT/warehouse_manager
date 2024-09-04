from flask import Flask, render_template, request, jsonify
import os
from barcode_utils import generate_barcode

app = Flask(__name__)

@app.route('/')
def index():
    return render_template('index.html')

@app.route('/generate_barcode', methods=['POST'])
def generate_barcode_route():
    product_number = request.form['product_number']
    entry_time = request.form['entry_time']
    quantity = request.form['quantity']

    try:
        barcode_path = generate_barcode(product_number, entry_time, quantity)
        return jsonify({'barcode_path': barcode_path})
    except Exception as e:
        return jsonify({'error': str(e)})

if __name__ == '__main__':
    app.run(debug=True, host='0.0.0.0')
