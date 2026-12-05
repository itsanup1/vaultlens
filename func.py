from PySide6.QtWidgets import QFileDialog, QMessageBox
from extract_engine import extract_from_pdf
import os

def on_item_selected(self, item):
    print(f"{self.path_label.text()}/{item.text()}")
    file_path = f"{self.path_label.text()}/{item.text()}"
    extract_from_pdf(self, file_path)
    

def select_folder(self):

    folder = QFileDialog.getExistingDirectory(
        self,
        "Select Your Folder"
    )

    if folder:

        self.path_label.setText(folder)

        self.file_list.clear()

        for filename in os.listdir(folder):

            full_path = os.path.join(folder, filename)

            if os.path.isfile(full_path):
                self.file_list.addItem(filename)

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
