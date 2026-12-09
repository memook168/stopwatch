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
