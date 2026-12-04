from PySide6.QtWidgets import QApplication, QMainWindow, QLabel, QWidget, QHBoxLayout, QGridLayout, QPushButton, QListWidget, QVBoxLayout, QLineEdit, QComboBox, QCheckBox, QRadioButton, QSlider, QProgressBar, QSpinBox, QDoubleSpinBox, QDateEdit, QTimeEdit, QDateTimeEdit
from PySide6.QtCore import Qt

class MainWindow(QMainWindow):

    def __init__(self):
        super().__init__()

        self.setWindowTitle("Hello World Application")
        container = QWidget()
        self.setCentralWidget(container)

        layout = QVBoxLayout(container)

        inner_container = QWidget()
        inner_layout = QHBoxLayout(inner_container)
        inner_container2 = QWidget()
        inner_layout2 = QHBoxLayout(inner_container2)

        

        button1 = QPushButton("Button 1")
        button1.clicked.connect(lambda: print("Button 1 clicked!"))

        button2 = QRadioButton("Radio Button 1")

        button3 = QCheckBox("Check Box 1")

        line_edit = QLineEdit()

        combo_box = QComboBox()
        combo_box.addItems(["Option 1", "Option 2", "Option 3"])

        text_edit = QLineEdit()

        list_widget = QListWidget()
        list_widget.addItems(["Item 1", "Item 2", "Item 3"])
        list_widget.itemClicked.connect(lambda item: print(f"Clicked on: {item.text()}"))
        list_widget.itemDoubleClicked.connect(lambda item: print(f"Double clicked on: {item.text()}"))

        label1 = QLabel("One")
        label1.setAlignment(Qt.AlignCenter)

        radio_button1 = QRadioButton("One")
        radio_button2 = QRadioButton("Two")
        radio_button3 = QRadioButton("Three")
        for r in [radio_button1, radio_button2, radio_button3]:
            r.clicked.connect(self.radio_button_clicked)

        inner_layout.addWidget(button1)
        inner_layout.addWidget(button2)
        inner_layout.addWidget(button3)

        inner_layout2.addWidget(radio_button1)
        inner_layout2.addWidget(radio_button2)  
        inner_layout2.addWidget(radio_button3)

        layout.addWidget(label1)
        layout.addWidget(line_edit)
        layout.addWidget(combo_box)
        layout.addWidget(text_edit)
        layout.addWidget(list_widget)
        layout.addWidget(inner_container)
        layout.addWidget(inner_container2)
    def radio_button_clicked(self):
        r= self.sender()
        if r.isChecked():
            print(f"{r.text()} is checked")
app = QApplication([])
window = MainWindow()
window.show()
app.exec()