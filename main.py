import base64
import sys

from PyQt5.QtCore import Qt
from PyQt5.QtGui import QPixmap, QIcon
from PyQt5.QtWidgets import (
    QApplication, QWidget, QLabel, QPushButton, QLineEdit,
    QGridLayout, QFileDialog, QCheckBox
)
from service import DataProcessor
from ico.icon_bese64 import icon_base64


class AppGUI(QWidget):
    def __init__(self):
        super().__init__()

        pixmap = QPixmap()
        pixmap.loadFromData(base64.b64decode(icon_base64))
        icon = QIcon(pixmap)
        self.setWindowIcon(icon)

        self.processor = DataProcessor()
        self.currentDf = None
        self.originalPath = ""
        self.use_filter = True
        self.initUI()

    def initUI(self):
        self.setWindowTitle("Fast Visualisation_v3")
        self.status = QLabel("Status: empty")
        self.status.setAlignment(Qt.AlignCenter)
        self.path_entry = QLineEdit()
        self.path_entry.setReadOnly(True)

        self.use_filter_checkbox = QCheckBox("Filters")
        self.use_filter_checkbox.setChecked(True)

        load_button = QPushButton("Load data")
        load_button.clicked.connect(self.load_data)

        save_button = QPushButton("Save data")
        save_button.clicked.connect(self.save_data)

        layout = QGridLayout()
        layout.addWidget(load_button, 0, 0)
        layout.addWidget(self.path_entry, 0, 1)
        layout.addWidget(self.use_filter_checkbox, 2, 0)
        layout.addWidget(save_button, 1, 0)
        layout.addWidget(self.status, 1, 1)

        self.setLayout(layout)
        self.resize(600, 100)

    def load_data(self):
        file_path, _ = QFileDialog.getOpenFileName(self, "Choose file")
        if file_path:
            self.originalPath = file_path
            use_filter = self.use_filter_checkbox.isChecked()
            self.currentDf = self.processor.draw(file_path, use_filter=use_filter)
            self.path_entry.setText(file_path)
            self.status.setText("Data loaded")
            self.status.setStyleSheet("background-color: lightblue")

    def save_data(self):
        if self.currentDf is not None:
            # self.status.setAlignment(Qt.AlignCenter)
            self.status.setText("Saving")
            self.status.setStyleSheet("background-color: orange")

            self.saveDataPyQt()

            self.status.setText("Data saved")
            self.status.setStyleSheet("background-color: green")
        else:
            self.status.setText("No data to save")
            self.status.setStyleSheet("background-color: red")

    def saveDataPyQt(self):
        folder = self.originalPath.rsplit("/", 1)[0]
        filename0 = self.originalPath.rsplit("/", 1)[-1]
        name, ext = filename0.rsplit(".", 1)
        filename = name + "_processed" + ".xlsx"

        options = QFileDialog.Options()
        file_path, _ = QFileDialog.getSaveFileName(
            self,
            "Save file as...",
            folder + "/" + filename,
            "Excel Files (*.xlsx);;All Files (*)",
            options=options
        )
        if file_path:
            self.currentDf.to_excel(file_path, index=False)


if __name__ == "__main__":
    app = QApplication(sys.argv)
    gui = AppGUI()
    gui.show()
    sys.exit(app.exec_())
