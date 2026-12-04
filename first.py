from PySide6.QtWidgets import QApplication, QMainWindow, QMessageBox

class MainWindow(QMainWindow):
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

    def show_about_dialog(self):
        QMessageBox.about(self, "About", "This is a simple PySide6 application.")

    def ask_yes_no(self):
        reply = QMessageBox.question(self, "Question", "Do you want to refresh?")
        if reply == QMessageBox.Yes:
            print("User chose to refresh.")
        else:
            print("User chose not to refresh.")

    def ask_choice(self):
        msg = QMessageBox(self)
        msg.setWindowTitle("Choice")
        msg.setText("Choose which programming language you prefer: ")

        python = msg.addButton("Python", QMessageBox.AcceptRole)
        cpp = msg.addButton("C++", QMessageBox.AcceptRole)
        java = msg.addButton("Java", QMessageBox.AcceptRole)

        msg.exec()
        if msg.clickedButton() == python:
            print("User chose Python.")
        elif msg.clickedButton() == cpp:
            print("User chose C++.")
        else:
            print("User chose Java.")
            

            
app = QApplication([])
window = MainWindow()
window.show()
app.exec()