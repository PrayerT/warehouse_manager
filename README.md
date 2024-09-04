# Warehouse Manager Web Application

This is a lightweight web-based warehouse management system converted from a PyQt5 desktop application, designed to run efficiently on a Raspberry Pi with limited resources.

## Features
- Generate and display barcodes based on product information.
- Use a web interface to input product details and download the barcode image.

## Installation
1. Clone the repository:
git clone https://github.com/your-repo/warehouse_manager.git cd warehouse_manager

2. Install the required Python packages:
pip install -r requirements.txt

3. Run the Flask application:
python app.py

4. Access the application in your web browser at `http://<your-raspberry-pi-ip>:5000/`.

## Usage
1. Enter the product number, entry date, and quantity in the web form.
2. Click "Generate Barcode" to create a barcode image.
3. The generated barcode image will be displayed on the page.

## Notes
- Make sure the font path in `barcode_utils.py` is correct for your system.
- The generated barcodes are saved in the `static/img/` directory.
