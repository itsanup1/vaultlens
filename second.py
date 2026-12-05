from PySide6.QtWidgets import QApplication, QMainWindow, QMessageBox, QFileDialog, QVBoxLayout, QLabel, QPushButton, QListWidget, QWidget

import sys
class MainWindow(QMainWindow):
    file_path = ""
    from func import on_item_selected , select_folder, show_about_dialog, ask_yes_no,ask_choice
    def __init__(self):
        super().__init__()
        self.setWindowTitle("Hello World Application")

        menubar = self.menuBar()
        file_menu = menubar.addMenu("File")
        edit_menu = menubar.addMenu("Edit")
        help_menu = menubar.addMenu("Help")

        refresh_action = edit_menu.addAction("Refresh")
        refresh_action.triggered.connect(self.ask_yes_no)
        choice_action = edit_menu.addAction("Choice")
        choice_action.triggered.connect(self.ask_choice) 

        about_action = help_menu.addAction("About")
        about_action.triggered.connect(self.show_about_dialog)

        sub_menu = file_menu.addMenu("Submenu")
        exit_action = sub_menu.addAction("Exit")
        exit_action.triggered.connect(self.close)
        
        self.setGeometry(300, 200, 500, 400)

        layout = QVBoxLayout()

        self.path_label = QLabel("No folder selected")

        self.select_button = QPushButton("Select Folder")
        self.select_button.clicked.connect(self.select_folder)

        self.file_list = QListWidget(self)
        self.file_list.itemClicked.connect(self.on_item_selected)

        layout.addWidget(self.path_label)
        layout.addWidget(self.select_button)
        layout.addWidget(self.file_list)

        container = QWidget()
        container.setLayout(layout)
        self.setCentralWidget(container)

            

            
app = QApplication(sys.argv)
window = MainWindow()
window.show()
app.exec()