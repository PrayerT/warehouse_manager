import json
from PyQt5.QtWidgets import QWidget, QVBoxLayout, QHBoxLayout, QLabel, QLineEdit, QPushButton, QSpinBox, QMessageBox
from PyQt5.QtCore import QDateTime
from utils.barcode_utils import generate_barcode

class EntryForm(QWidget):
    def __init__(self, parent):
        super().__init__(parent)
        self.initUI()
        self.products = []
        self.product_count = 1

    def initUI(self):
        self.form_layout = QVBoxLayout(self)

        # 创建表单控件
        self.product_label = QLabel('产品编号:')
        self.product_input = QLineEdit(self)
        self.product_input.setFixedHeight(30)  # 设置输入框高度
        self.product_input.setMinimumWidth(200)  # 设置输入框最小宽度
        self.product_input.textChanged.connect(self.check_input_validity)  # 连接输入框内容变化事件

        self.quantity_label = QLabel('入库数量:')
        self.quantity_input = QSpinBox(self)
        self.quantity_input.setFixedHeight(30)  # 设置输入框高度
        self.quantity_input.setMinimumWidth(200)  # 设置输入框最小宽度
        self.quantity_input.setRange(1, 1000000)

        self.print_copies_label = QLabel('打印张数:')
        self.print_copies_input = QSpinBox(self)
        self.print_copies_input.setFixedHeight(30)  # 设置输入框高度
        self.print_copies_input.setMinimumWidth(200)  # 设置输入框最小宽度
        self.print_copies_input.setRange(1, 1000)

        # 添加产品、开始打印和返回按钮的布局
        button_layout = QHBoxLayout()

        self.back_button = QPushButton('返回', self)
        self.back_button.setFixedSize(100, 40)  # 设置按钮大小
        self.back_button.clicked.connect(self.return_to_main)

        self.add_product_button = QPushButton('添加产品', self)
        self.add_product_button.setFixedSize(100, 40)  # 设置按钮大小
        self.add_product_button.setEnabled(False)  # 初始禁用
        self.add_product_button.clicked.connect(self.add_product)

        self.start_print_button = QPushButton('开始打印', self)
        self.start_print_button.setFixedSize(100, 40)  # 设置按钮大小
        self.start_print_button.setEnabled(False)  # 初始禁用
        self.start_print_button.clicked.connect(self.start_print)

        # 将按钮添加到水平布局中
        button_layout.addWidget(self.back_button)
        button_layout.addWidget(self.add_product_button)
        button_layout.addWidget(self.start_print_button)

        # 将控件添加到表单布局中
        self.form_layout.addWidget(self.product_label)
        self.form_layout.addWidget(self.product_input)
        self.form_layout.addWidget(self.quantity_label)
        self.form_layout.addWidget(self.quantity_input)
        self.form_layout.addWidget(self.print_copies_label)
        self.form_layout.addWidget(self.print_copies_input)
        self.form_layout.addLayout(button_layout)  # 将按钮布局添加到表单布局中

    def check_input_validity(self):
        # 检查产品编号是否为空，如果为空则禁用按钮
        product_id = self.product_input.text().strip()
        is_valid = bool(product_id)
        print(f"产品编号：{product_id} 有效：{is_valid}")  # 调试输出，检查产品编号状态
        self.add_product_button.setEnabled(is_valid)
        self.start_print_button.setEnabled(is_valid)

    def show_form(self):
        # 当前时间
        self.current_time = QDateTime.currentDateTime().toString("yyyy-MM-dd HH:00:00")

        # 更新标题
        self.form_layout.itemAt(0).widget().setText(f"{self.current_time}: 产品1")

        # 重置产品信息
        self.products = []
        self.product_count = 1

        # 清空所有输入框
        self.product_input.clear()
        self.quantity_input.setValue(1)
        self.print_copies_input.setValue(1)

        # 检查输入框有效性以正确初始化按钮状态
        self.check_input_validity()

    def add_product(self):
        product_data = {
            "product_number": self.product_input.text(),
            "entry_time": self.current_time,
            "quantity": self.quantity_input.value(),
            "print_copies": self.print_copies_input.value()
        }
        self.products.append(product_data)

        # 清空输入框并增加标题
        self.product_count += 1
        self.form_layout.itemAt(0).widget().setText(f"{self.current_time}: 产品{self.product_count}")
        self.product_input.clear()
        self.quantity_input.setValue(1)
        self.print_copies_input.setValue(1)

        # 检查输入框有效性
        self.check_input_validity()

    def start_print(self):
        # 将当前页面的信息添加到 products 列表中
        self.add_product()

        # 记录所有页面信息
        for product in self.products:
            generate_barcode(product["product_number"], product["entry_time"], product["quantity"])

        # 打印输出到控制台
        output = {
            "timestamp": self.current_time,
            "products": self.products
        }
        print(json.dumps(output, ensure_ascii=False, indent=4))

        # 弹出确认消息框
        QMessageBox.information(self, '打印成功', '所有产品条形码已生成并打印信息已记录。')

        # 返回主界面
        self.return_to_main()

    def return_to_main(self):
        # 调用主窗口的返回主界面方法
        self.parent().return_to_main()
