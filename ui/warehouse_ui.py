from PyQt5.QtWidgets import QWidget, QVBoxLayout, QHBoxLayout, QLabel, QLineEdit, QPushButton, QSpinBox, QMessageBox
from PyQt5.QtCore import QDateTime
from utils.barcode_utils import generate_barcode
import json

class WarehouseSystem(QWidget):
    def __init__(self):
        super().__init__()

        self.initUI()

    def initUI(self):
        self.setWindowTitle('出入库管理系统')

        # 设置固定窗口大小
        self.setFixedSize(400, 300)

        self.layout = QVBoxLayout()

        # 创建主界面的水平布局，包含入库和出库按钮
        button_layout_main = QHBoxLayout()

        # 入库按钮
        self.entry_button = QPushButton('入库', self)
        self.entry_button.setFixedSize(100, 40)  # 设置按钮大小
        self.entry_button.clicked.connect(self.show_entry_form)

        # 出库按钮（暂时只设置外观，没有连接具体功能）
        self.exit_button = QPushButton('出库', self)
        self.exit_button.setFixedSize(100, 40)  # 设置按钮大小
        # self.exit_button.clicked.connect(self.show_exit_form)  # 需要时可以定义出库功能

        # 将入库和出库按钮添加到主界面的水平布局中
        button_layout_main.addWidget(self.entry_button)
        button_layout_main.addWidget(self.exit_button)

        # 将主界面的按钮布局添加到主布局中
        self.layout.addLayout(button_layout_main)

        # 创建一个容器用于存放入库表单的控件
        self.form_container = QWidget()
        self.form_layout = QVBoxLayout(self.form_container)

        # 创建表单控件
        self.product_label = QLabel('产品编号:')
        self.product_input = QLineEdit(self)
        self.product_input.setFixedHeight(30)  # 设置输入框高度
        self.product_input.setMinimumWidth(200)  # 设置输入框最小宽度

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
        self.add_product_button.clicked.connect(self.add_product)

        self.start_print_button = QPushButton('开始打印', self)
        self.start_print_button.setFixedSize(100, 40)  # 设置按钮大小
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

        # 隐藏表单控件
        self.form_container.setVisible(False)
        self.layout.addWidget(self.form_container)

        # 初始化产品列表
        self.products = []
        self.product_count = 1

        self.setLayout(self.layout)
        self.show()

    def show_entry_form(self):
        # 隐藏主界面按钮
        self.entry_button.setVisible(False)
        self.exit_button.setVisible(False)

        # 当前时间
        self.current_time = QDateTime.currentDateTime().toString("yyyy-MM-dd HH:00:00")

        # 显示表单
        self.form_container.setVisible(True)

        # 更新标题
        self.form_layout.itemAt(0).widget().setText(f"{self.current_time}: 产品1")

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
        # 隐藏表单
        self.form_container.setVisible(False)

        # 显示主界面按钮
        self.entry_button.setVisible(True)
        self.exit_button.setVisible(True)

        # 重置产品信息
        self.products = []
        self.product_count = 1

        # 清空所有输入框
        self.product_input.clear()
        self.quantity_input.setValue(1)
        self.print_copies_input.setValue(1)
