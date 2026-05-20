from PySide6.QtWidgets import (QMainWindow, QLabel, QPushButton, 
                               QVBoxLayout, QWidget, QCheckBox, QGroupBox, QProgressBar)
from PySide6.QtCore import Qt

import theme
import data

class CuteApp(QMainWindow):
    def __init__(self):
        super().__init__()
        self.setWindowTitle("My Cute Planner 🌸")
        self.resize(350, 480) # قمنا بزيادة الطول قليلاً ليتسع للشريط
        
        self.setStyleSheet(theme.WINDOW_BG) 

        central = QWidget()
        self.setCentralWidget(central)
        layout = QVBoxLayout(central)

        # Main Title
        title = QLabel("✨ My Daily Routine ✨")
        title.setAlignment(Qt.AlignCenter)
        title.setStyleSheet(theme.TITLE_STYLE)
        layout.addWidget(title)

        # Progress Bar (الإضافة الجديدة)
        self.progress = QProgressBar()
        self.progress.setRange(0, 100)
        self.progress.setValue(0)
        self.progress.setStyleSheet(theme.PROGRESS_BAR_STYLE)
        layout.addWidget(self.progress)

        # Checkboxes Group
        group = QGroupBox("Today's Tasks 🎀:")
        group.setStyleSheet(theme.GROUP_BOX_STYLE)
        vbox = QVBoxLayout()
        
        self.cb1 = QCheckBox("Drink 8 glasses of water 💧")
        self.cb2 = QCheckBox("Skincare routine 🫧")
        self.cb3 = QCheckBox("Read 10 pages of a book 📖")
        
        self.cb1.setStyleSheet(theme.CHECKBOX_STYLE)
        self.cb2.setStyleSheet(theme.CHECKBOX_STYLE)
        self.cb3.setStyleSheet(theme.CHECKBOX_STYLE)

        # ربط المربعات بدالة حساب التقدم
        self.cb1.stateChanged.connect(self.update_progress)
        self.cb2.stateChanged.connect(self.update_progress)
        self.cb3.stateChanged.connect(self.update_progress)

        vbox.addWidget(self.cb1)
        vbox.addWidget(self.cb2)
        vbox.addWidget(self.cb3)
        group.setLayout(vbox)
        layout.addWidget(group)

        # Sweet Message Button
        self.btn = QPushButton("🌸 Click for a sweet message 🌸")
        self.btn.setStyleSheet(theme.BUTTON_STYLE)
        self.btn.clicked.connect(self.show_quote)
        layout.addWidget(self.btn)

        # Quote Label
        self.quote_label = QLabel("")
        self.quote_label.setAlignment(Qt.AlignCenter)
        self.quote_label.setStyleSheet(theme.QUOTE_STYLE)
        self.quote_label.setWordWrap(True)
        layout.addWidget(self.quote_label)

    # الدالة الذكية الجديدة لحساب التقدم
    def update_progress(self):
        completed_tasks = 0
        if self.cb1.isChecked(): completed_tasks += 1
        if self.cb2.isChecked(): completed_tasks += 1
        if self.cb3.isChecked(): completed_tasks += 1
        
        # حساب النسبة المئوية
        percentage = int((completed_tasks / 3) * 100)
        self.progress.setValue(percentage)
        
        # رسالة خاصة عند إنجاز 100% من المهام
        if percentage == 100:
            self.quote_label.setText("Amazing job! You completed all your tasks today! 🌟💖")
        elif self.quote_label.text() == "Amazing job! You completed all your tasks today! 🌟💖":
            # إخفاء الرسالة إذا قام المستخدم بإلغاء إحدى المهام
            self.quote_label.clear()

    def show_quote(self):
        self.quote_label.setText(data.get_random_quote())