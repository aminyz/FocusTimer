from PySide6.QtWidgets import (
    QWidget, QLabel, QPushButton,
    QVBoxLayout, QHBoxLayout, QComboBox, QMessageBox
)
from PySide6.QtCore import QTimer, Qt

from core.timer_engine import TimerEngine
from core.task_manager import TaskManager
from core.session_manager import SessionManager
from ui.task_dialog import TaskDialog


class MainWindow(QWidget):
    def __init__(self, db):
        super().__init__()

        self.timer = TimerEngine()
        self.task_manager = TaskManager(db)
        self.session_manager = SessionManager(db)

        self.setWindowTitle("FocusTimer")
        self.resize(480, 400)

        # ----- Task Selector -----
        self.task_selector = QComboBox()
        self.load_tasks()

        self.new_task_btn = QPushButton("+ New Task")
        self.delete_task_btn = QPushButton("🗑 Delete Task")  # دکمه حذف

        # ----- Timer Display -----
        self.time_label = QLabel("00:00:00")
        self.time_label.setAlignment(Qt.AlignCenter)

        # ----- Control Buttons -----
        self.start_btn = QPushButton("Start")
        self.start_btn.setObjectName("primary")
        self.stop_btn = QPushButton("Stop")

        # ----- Layouts -----
        top = QHBoxLayout()
        top.addWidget(self.task_selector)
        top.addWidget(self.new_task_btn)
        top.addWidget(self.delete_task_btn)

        btns = QHBoxLayout()
        btns.addWidget(self.start_btn)
        btns.addWidget(self.stop_btn)

        main_layout = QVBoxLayout()
        main_layout.addLayout(top)
        main_layout.addWidget(self.time_label)
        main_layout.addLayout(btns)
        main_layout.setSpacing(20)
        main_layout.setContentsMargins(20, 20, 20, 20)

        self.setLayout(main_layout)

        # ----- Connect Signals -----
        self.new_task_btn.clicked.connect(self.create_task)
        self.delete_task_btn.clicked.connect(self.delete_task)
        self.start_btn.clicked.connect(self.timer.start)
        self.stop_btn.clicked.connect(self.stop_session)

        # ----- UI Timer -----
        self.ui_timer = QTimer()
        self.ui_timer.timeout.connect(self.update_time)
        self.ui_timer.start(1000)

    # ----- Load Tasks from DB -----
    def load_tasks(self):
        self.task_selector.clear()
        for t in self.task_manager.get_tasks():
            self.task_selector.addItem(t[1], t[0])

    # ----- Create New Task -----
    def create_task(self):
        dialog = TaskDialog()
        if dialog.exec():
            task_name = dialog.name_input.text().strip()
            if task_name:
                self.task_manager.add_task(task_name)
                self.load_tasks()

    # ----- Delete Selected Task -----
    def delete_task(self):
        current_index = self.task_selector.currentIndex()
        if current_index >= 0:
            task_id = self.task_selector.currentData()
            reply = QMessageBox.question(
                self, "Delete Task",
                f"Are you sure you want to delete the task '{self.task_selector.currentText()}'?",
                QMessageBox.Yes | QMessageBox.No
            )
            if reply == QMessageBox.Yes:
                self.task_manager.delete_task(task_id)
                self.load_tasks()

    # ----- Update Timer Display -----
    def update_time(self):
        t = int(self.timer.get_elapsed())
        h = t // 3600
        m = (t % 3600) // 60
        s = t % 60
        self.time_label.setText(f"{h:02}:{m:02}:{s:02}")

    # ----- Stop Session & Save to DB -----
    def stop_session(self):
        session = self.timer.stop_and_get_session()
        if session:
            task_id = self.task_selector.currentData()
            self.session_manager.set_task(task_id)
            self.session_manager.save_session(
                session["start"].isoformat(),
                session["end"].isoformat(),
                session["duration"]
            )
            self.time_label.setText("00:00:00")
            self.timer.elapsed = 0
            self.timer.start_time = None

    def load_tasks(self):
        self.task_selector.clear()  # پاک کردن لیست قبلی

        for t in self.task_manager.get_tasks():
            task_id = t[0]        # شناسه Task
            task_name = t[1]      # نام Task

            # --- محاسبه زمان کل سپری شده برای این Task ---
            total_seconds = self.session_manager.get_total_for_task(task_id)
            h = total_seconds // 3600
            m = (total_seconds % 3600) // 60

            # --- متن نمایش داده شده در ComboBox ---
            display_text = f"{task_name} ({h}h {m}m)" if total_seconds > 0 else task_name

            # --- اضافه کردن به ComboBox ---
            index = self.task_selector.count()
            self.task_selector.addItem(display_text, task_id)

            # --- رنگ‌بندی بر اساس زمان ---
            if total_seconds > 3600:
                self.task_selector.setItemData(index, Qt.red, Qt.ForegroundRole)
            elif total_seconds > 1800:
                self.task_selector.setItemData(index, Qt.darkYellow, Qt.ForegroundRole)
            else:
                self.task_selector.setItemData(index, Qt.darkGreen, Qt.ForegroundRole)

