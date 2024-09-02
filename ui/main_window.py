from PyQt5.QtWidgets import QWidget, QVBoxLayout, QHBoxLayout, QPushButton
from ui.entry_form import EntryForm

class MainWindow(QWidget):
    def __init__(self):
        super().__init__()
        self.initUI()

    def initUI(self):
        self.setWindowTitle('出入库管理系统')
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

        # 将入库和出库按钮添加到主界面的水平布局中
        button_layout_main.addWidget(self.entry_button)
        button_layout_main.addWidget(self.exit_button)

        # 将主界面的按钮布局添加到主布局中
        self.layout.addLayout(button_layout_main)

        # 初始化并隐藏入库表单
        self.entry_form = EntryForm(self)
        self.layout.addWidget(self.entry_form)
        self.entry_form.setVisible(False)

        self.setLayout(self.layout)

    def show_entry_form(self):
        # 隐藏主界面按钮
        self.entry_button.setVisible(False)
        self.exit_button.setVisible(False)

        # 显示入库表单
        self.entry_form.setVisible(True)

    def return_to_main(self):
        # 隐藏入库表单
        self.entry_form.setVisible(False)

        # 显示主界面按钮
        self.entry_button.setVisible(True)
        self.exit_button.setVisible(True)
