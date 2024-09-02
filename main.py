from PyQt5.QtWidgets import QApplication
from ui.warehouse_ui import WarehouseSystem
import sys

if __name__ == '__main__':
    app = QApplication(sys.argv)
    ex = WarehouseSystem()
    sys.exit(app.exec_())
