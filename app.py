from flask import Flask, render_template, request, jsonify
from barcode_utils import generate_barcode
import json
from datetime import datetime

app = Flask(__name__)

# 首页路由
@app.route('/')
def index():
    return render_template('index.html')

# 处理 GET 和 POST 请求的 /entry 路由
@app.route('/entry', methods=['GET', 'POST'])
def entry_form():
    if request.method == 'POST':
        try:
            # 获取 JSON 数据
            product_data = request.get_json()

            if not product_data:
                return jsonify({'status': 'error', 'message': 'Invalid data'}), 400

            # 处理每个产品数据
            for product in product_data:
                product_number = product.get('product_number')
                quantity = product.get('quantity')
                print_copies = product.get('print_copies')
                entry_time = datetime.now().strftime("%Y-%m-%d %H:%M:%S")

                # 确保每个必需字段都有值
                if not all([product_number, quantity, print_copies]):
                    return jsonify({'status': 'error', 'message': 'Missing data fields'}), 400

                # 生成条形码
                generate_barcode(product_number, entry_time, quantity)

                # 打印或记录处理后的数据
                output = {
                    "timestamp": entry_time,
                    "product_number": product_number,
                    "quantity": quantity,
                    "print_copies": print_copies
                }
                print(json.dumps(output, ensure_ascii=False, indent=4))

            return jsonify({'status': 'success'}), 200

        except Exception as e:
            return jsonify({'status': 'error', 'message': str(e)}), 500

    # 如果是 GET 请求，渲染表单页面
    return render_template('entry_form.html')

if __name__ == '__main__':
    app.run(debug=True, host='0.0.0.0')
