import sys

from PyQt5.QtCore import QLocale, Qt
from PyQt5.QtWidgets import QApplication, QHBoxLayout, QLabel, QPushButton, QVBoxLayout, QWidget


STYLE = """
QWidget {
    background-color: #f3f3f3;
    font-family: Calibri, "Segoe UI", Arial, sans-serif;
}
QLabel#timeLabel {
    background-color: #bde4fb;
    border-radius: 18px;
    color: #000000;
    font-size: 110px;
    font-weight: bold;
    padding: 10px;
}
QPushButton {
    background-color: #e6e6e6;
    border: 1px solid #b9b9b9;
    font-size: 42px;
    font-weight: bold;
    padding: 10px;
}
QPushButton:hover {
    background-color: #dcecfb;
}
QPushButton:pressed {
    background-color: #c4dff7;
}
"""


class StopwatchPage(QWidget):
    def __init__(self, parent=None):
        super().__init__(parent)
        self.build_ui()

    def build_ui(self):
        self.time_label = QLabel("00:00:00.00")
        self.time_label.setObjectName("timeLabel")
        self.time_label.setAlignment(Qt.AlignCenter)

        self.start_button = QPushButton("Start")
        self.stop_button = QPushButton("Stop")
        self.reset_button = QPushButton("Reset")

        button_row = QHBoxLayout()
        button_row.addWidget(self.start_button)
        button_row.addWidget(self.stop_button)
        button_row.addWidget(self.reset_button)

        layout = QVBoxLayout()
        layout.addWidget(self.time_label)
        layout.addLayout(button_row)
        self.setLayout(layout)


def main():
    QLocale.setDefault(QLocale(QLocale.English, QLocale.UnitedStates))
    app = QApplication(sys.argv)
    window = StopwatchPage()
    window.setWindowTitle("Stopwatch")
    window.setStyleSheet(STYLE)
    window.resize(760, 320)
    window.show()
    sys.exit(app.exec_())


if __name__ == "__main__":
    main()

import sys
from PyQt5.QtCore import QLocale, Qt, QTime, QTimer
from PyQt5.QtWidgets import QApplication, QHBoxLayout, QLabel, QPushButton, QVBoxLayout, QWidget

STYLE = """
QWidget {
    background-color: #f3f3f3;
    font-family: Calibri, "Segoe UI", Arial, sans-serif;
}
QLabel#timeLabel {
    background-color: #bde4fb;
    border-radius: 18px;
    color: #000000;
    font-size: 110px;
    font-weight: bold;
    padding: 10px;
}
QPushButton {
    background-color: #e6e6e6;
    border: 1px solid #b9b9b9;
    font-size: 42px;
    font-weight: bold;
    padding: 10px;
}
QPushButton:hover {
    background-color: #dcecfb;
}
QPushButton:pressed {
    background-color: #c4dff7;
}
"""

class StopwatchPage(QWidget):
    def __init__(self, parent=None):
        super().__init__(parent)
        self.time = QTime(0, 0, 0)
        self.timer = QTimer(self)
        self.timer.timeout.connect(self.update_display)

        self.build_ui()
        self.connect_signals()

    def build_ui(self):
        self.time_label = QLabel("00:00:00.00")
        self.time_label.setObjectName("timeLabel")
        self.time_label.setAlignment(Qt.AlignCenter)

        self.start_button = QPushButton("Start")
        self.stop_button = QPushButton("Stop")
        self.reset_button = QPushButton("Reset")

        button_row = QHBoxLayout()
        button_row.addWidget(self.start_button)
        button_row.addWidget(self.stop_button)
        button_row.addWidget(self.reset_button)

        layout = QVBoxLayout()
        layout.addWidget(self.time_label)
        layout.addLayout(button_row)
        self.setLayout(layout)

    def connect_signals(self):
        self.start_button.clicked.connect(self.start)
        self.stop_button.clicked.connect(self.stop)
        self.reset_button.clicked.connect(self.reset)

    def format_time(self):
        t = self.time
        return f"{t.hour():02d}:{t.minute():02d}:{t.second():02d}.{t.msec() // 10:02d}"

    def start(self):
        self.timer.start(10)

    def stop(self):
        pass

    def reset(self):
        pass

    def update_display(self):
        self.time = self.time.addMSecs(10)
        self.time_label.setText(self.format_time())

def main():
    QLocale.setDefault(QLocale(QLocale.English, QLocale.UnitedStates))
    app = QApplication(sys.argv)
    window = StopwatchPage()
    window.setWindowTitle("Stopwatch")
    window.setStyleSheet(STYLE)
    window.resize(760, 320)
    window.show()
    sys.exit(app.exec_())

if __name__ == "__main__":
    main()

import sys
from PyQt5.QtCore import QLocale, Qt, QTime, QTimer
from PyQt5.QtWidgets import QApplication, QHBoxLayout, QLabel, QPushButton, QVBoxLayout, QWidget

STYLE = """
QWidget {
    background-color: #f3f3f3;
    font-family: Calibri, "Segoe UI", Arial, sans-serif;
}
QLabel#timeLabel {
    background-color: #bde4fb;
    border-radius: 18px;
    color: #000000;
    font-size: 110px;
    font-weight: bold;
    padding: 10px;
}
QPushButton {
    background-color: #e6e6e6;
    border: 1px solid #b9b9b9;
    font-size: 42px;
    font-weight: bold;
    padding: 10px;
}
QPushButton:hover {
    background-color: #dcecfb;
}
QPushButton:pressed {
    background-color: #c4dff7;
}
"""

class StopwatchPage(QWidget):
    def __init__(self, parent=None):
        super().__init__(parent)
        self.time = QTime(0, 0, 0)
        self.timer = QTimer(self)
        self.timer.timeout.connect(self.update_display)

        self.build_ui()
        self.connect_signals()

    def build_ui(self):
        self.time_label = QLabel("00:00:00.00")
        self.time_label.setObjectName("timeLabel")
        self.time_label.setAlignment(Qt.AlignCenter)

        self.start_button = QPushButton("Start")
        self.stop_button = QPushButton("Stop")
        self.reset_button = QPushButton("Reset")

        button_row = QHBoxLayout()
        button_row.addWidget(self.start_button)
        button_row.addWidget(self.stop_button)
        button_row.addWidget(self.reset_button)

        layout = QVBoxLayout()
        layout.addWidget(self.time_label)
        layout.addLayout(button_row)
        self.setLayout(layout)

    def connect_signals(self):
        self.start_button.clicked.connect(self.start)
        self.stop_button.clicked.connect(self.stop)
        self.reset_button.clicked.connect(self.reset)

    def format_time(self):
        t = self.time
        return f"{t.hour():02d}:{t.minute():02d}:{t.second():02d}.{t.msec() // 10:02d}"

    def start(self):
        self.timer.start(10)

    def stop(self):
        self.timer.stop()

    def reset(self):
        self.timer.stop()
        self.time = QTime(0, 0, 0)
        self.time_label.setText(self.format_time())

    def update_display(self):
        self.time = self.time.addMSecs(10)
        self.time_label.setText(self.format_time())

def main():
    QLocale.setDefault(QLocale(QLocale.English, QLocale.UnitedStates))
    app = QApplication(sys.argv)
    window = StopwatchPage()
    window.setWindowTitle("Stopwatch")
    window.setStyleSheet(STYLE)
    window.resize(760, 320)
    window.show()
    sys.exit(app.exec_())

if __name__ == "__main__":
    main()

import sys

from PyQt5.QtCore import QLocale, Qt, QTime, QTimer
from PyQt5.QtWidgets import (
    QApplication,
    QHBoxLayout,
    QLabel,
    QListWidget,
    QPushButton,
    QVBoxLayout,
    QWidget,
)


STYLE = """
QWidget {
    background-color: #f3f3f3;
    font-family: Calibri, "Segoe UI", Arial, sans-serif;
}
QLabel#timeLabel {
    background-color: #bde4fb;
    border-radius: 18px;
    color: #000000;
    font-size: 110px;
    font-weight: bold;
    padding: 10px;
}
QPushButton {
    background-color: #e6e6e6;
    border: 1px solid #b9b9b9;
    font-size: 42px;
    font-weight: bold;
    padding: 10px;
}
QPushButton:hover {
    background-color: #dcecfb;
}
QPushButton:pressed {
    background-color: #c4dff7;
}
QListWidget {
    background-color: #ffffff;
    border: 1px solid #b9b9b9;
    font-family: Consolas, "Courier New", monospace;
    font-size: 18px;
}
"""


class StopwatchPage(QWidget):
    def __init__(self, parent=None):
        super().__init__(parent)
        self.time = QTime(0, 0, 0)
        self.timer = QTimer(self)
        self.timer.timeout.connect(self.update_display)

        self.build_ui()
        self.connect_signals()

    def build_ui(self):
        self.time_label = QLabel("00:00:00.00")
        self.time_label.setObjectName("timeLabel")
        self.time_label.setAlignment(Qt.AlignCenter)

        self.start_button = QPushButton("Start")
        self.stop_button = QPushButton("Stop")
        self.reset_button = QPushButton("Reset")
        self.lap_button = QPushButton("Lap")

        button_row = QHBoxLayout()
        button_row.addWidget(self.start_button)
        button_row.addWidget(self.stop_button)
        button_row.addWidget(self.reset_button)
        button_row.addWidget(self.lap_button)

        self.lap_list = QListWidget()

        layout = QVBoxLayout()
        layout.addWidget(self.time_label)
        layout.addLayout(button_row)
        layout.addWidget(self.lap_list, 1)
        self.setLayout(layout)

    def connect_signals(self):
        self.start_button.clicked.connect(self.start)
        self.stop_button.clicked.connect(self.stop)
        self.reset_button.clicked.connect(self.reset)
        self.lap_button.clicked.connect(self.lap)

    def format_time(self):
        t = self.time
        return f"{t.hour():02d}:{t.minute():02d}:{t.second():02d}.{t.msec() // 10:02d}"

    def start(self):
        self.timer.start(10)

    def stop(self):
        self.timer.stop()

    def reset(self):
        self.timer.stop()
        self.time = QTime(0, 0, 0)
        self.time_label.setText(self.format_time())
        self.lap_list.clear()

    def lap(self):
        if not self.timer.isActive():
            return
        number = self.lap_list.count() + 1
        self.lap_list.addItem(f"Lap {number}: {self.format_time()}")
        self.lap_list.scrollToBottom()

    def update_display(self):
        self.time = self.time.addMSecs(10)
        self.time_label.setText(self.format_time())


def main():
    QLocale.setDefault(QLocale(QLocale.English, QLocale.UnitedStates))
    app = QApplication(sys.argv)
    window = StopwatchPage()
    window.setWindowTitle("Stopwatch")
    window.setStyleSheet(STYLE)
    window.resize(760, 600)
    window.show()
    sys.exit(app.exec_())


if __name__ == "__main__":
    main()

import json
import sys
from datetime import datetime
from pathlib import Path

from PyQt5.QtCore import QLocale, Qt, QTime, QTimer
from PyQt5.QtGui import QKeySequence
from PyQt5.QtWidgets import (
    QApplication,
    QHBoxLayout,
    QLabel,
    QListWidget,
    QPushButton,
    QShortcut,
    QVBoxLayout,
    QWidget,
)


STYLE = """
QWidget {
    background-color: #f3f3f3;
    font-family: Calibri, "Segoe UI", Arial, sans-serif;
}
QLabel#timeLabel {
    background-color: #bde4fb;
    border-radius: 18px;
    color: #000000;
    font-size: 110px;
    font-weight: bold;
    padding: 10px;
}
QPushButton {
    background-color: #e6e6e6;
    border: 1px solid #b9b9b9;
    font-size: 42px;
    font-weight: bold;
    padding: 10px;
}
QPushButton:hover {
    background-color: #dcecfb;
}
QPushButton:pressed {
    background-color: #c4dff7;
}
QListWidget {
    background-color: #ffffff;
    border: 1px solid #b9b9b9;
    font-family: Consolas, "Courier New", monospace;
    font-size: 18px;
}
QLabel#recordLabel {
    font-size: 22px;
    font-weight: bold;
    color: #1f5f8b;
}
"""


DATA_DIR = Path(__file__).resolve().parent
RECORD_FILE = DATA_DIR / "record.json"


def read_json(path):
    try:
        data = json.loads(path.read_text(encoding="utf-8"))
    except (OSError, ValueError):
        return {}
    return data if isinstance(data, dict) else {}


def write_json(path, data):
    path.write_text(json.dumps(data, indent=2, ensure_ascii=False), encoding="utf-8")


def load_record():
    try:
        return max(0, int(read_json(RECORD_FILE).get("longest_ms", 0)))
    except (TypeError, ValueError):
        return 0


def save_record(ms):
    write_json(RECORD_FILE, {"longest_ms": int(ms), "saved_at": datetime.now().isoformat(timespec="seconds")})


def format_ms(ms):
    ms = int(ms)
    return f"{ms // 3600000:02d}:{ms // 60000 % 60:02d}:{ms // 1000 % 60:02d}.{ms % 1000 // 10:02d}"


class StopwatchPage(QWidget):
    def __init__(self, parent=None):
        super().__init__(parent)
        self.time = QTime(0, 0, 0)
        self.longest_ms = load_record()
        self.timer = QTimer(self)
        self.timer.timeout.connect(self.update_display)

        self.build_ui()
        self.connect_signals()
        self.create_shortcuts()
        self.update_record_label()

    def build_ui(self):
        self.time_label = QLabel("00:00:00.00")
        self.time_label.setObjectName("timeLabel")
        self.time_label.setAlignment(Qt.AlignCenter)

        self.start_button = QPushButton("Start")
        self.stop_button = QPushButton("Stop")
        self.reset_button = QPushButton("Reset")
        self.lap_button = QPushButton("Lap")
        for button in (self.start_button, self.stop_button, self.reset_button, self.lap_button):
            button.setFocusPolicy(Qt.NoFocus)

        button_row = QHBoxLayout()
        button_row.addWidget(self.start_button)
        button_row.addWidget(self.stop_button)
        button_row.addWidget(self.reset_button)
        button_row.addWidget(self.lap_button)

        self.record_label = QLabel()
        self.record_label.setObjectName("recordLabel")
        self.record_label.setAlignment(Qt.AlignCenter)

        self.lap_list = QListWidget()
        self.lap_list.setFocusPolicy(Qt.NoFocus)

        self.hint_label = QLabel("Space = Start/Stop   L = Lap   R = Reset")
        self.hint_label.setAlignment(Qt.AlignCenter)

        layout = QVBoxLayout()
        layout.addWidget(self.time_label)
        layout.addLayout(button_row)
        layout.addWidget(self.record_label)
        layout.addWidget(self.lap_list, 1)
        layout.addWidget(self.hint_label)
        self.setLayout(layout)

    def connect_signals(self):
        self.start_button.clicked.connect(self.start)
        self.stop_button.clicked.connect(self.stop)
        self.reset_button.clicked.connect(self.reset)
        self.lap_button.clicked.connect(self.lap)

    def create_shortcuts(self):
        QShortcut(QKeySequence(Qt.Key_Space), self, activated=self.toggle)
        QShortcut(QKeySequence(Qt.Key_L), self, activated=self.lap)
        QShortcut(QKeySequence(Qt.Key_R), self, activated=self.reset)

    def current_ms(self):
        return QTime(0, 0, 0).msecsTo(self.time)

    def start(self):
        self.timer.start(10)

    def stop(self):
        self.timer.stop()
        self.check_record(self.current_ms())

    def toggle(self):
        if self.timer.isActive():
            self.stop()
        else:
            self.start()

    def reset(self):
        self.timer.stop()
        self.check_record(self.current_ms())
        self.time = QTime(0, 0, 0)
        self.time_label.setText(format_ms(0))
        self.lap_list.clear()

    def lap(self):
        if not self.timer.isActive():
            return
        number = self.lap_list.count() + 1
        self.lap_list.addItem(f"Lap {number}: {format_ms(self.current_ms())}")
        self.lap_list.scrollToBottom()

    def check_record(self, ms):
        if ms > self.longest_ms:
            self.longest_ms = ms
            save_record(ms)
            self.update_record_label()

    def update_record_label(self):
        self.record_label.setText(f"Longest Time: {format_ms(self.longest_ms)}")

    def update_display(self):
        self.time = self.time.addMSecs(10)
        self.time_label.setText(format_ms(self.current_ms()))


def main():
    QLocale.setDefault(QLocale(QLocale.English, QLocale.UnitedStates))
    app = QApplication(sys.argv)
    window = StopwatchPage()
    window.setWindowTitle("Stopwatch")
    window.setStyleSheet(STYLE)
    window.resize(760, 600)
    window.show()
    sys.exit(app.exec_())


if __name__ == "__main__":
    main()