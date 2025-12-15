from PySide6.QtWidgets import (
    QDialog, QVBoxLayout, QLabel,
    QLineEdit, QPushButton
)


class TaskDialog(QDialog):
    def __init__(self):
        super().__init__()
        self.setWindowTitle("New Task")
        self.resize(300, 180)

        self.name_input = QLineEdit()
        self.name_input.setPlaceholderText("Task name")

        self.save_btn = QPushButton("Create Task")
        self.save_btn.setObjectName("primary")

        layout = QVBoxLayout()
        layout.addWidget(QLabel("Create New Task"))
        layout.addWidget(self.name_input)
        layout.addWidget(self.save_btn)

        self.setLayout(layout)

        # 🔑 این خط کلیدی است
        self.save_btn.clicked.connect(self.accept)
