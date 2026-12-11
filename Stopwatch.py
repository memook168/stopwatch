import csv
import json
import sys
from datetime import datetime
from pathlib import Path

from PyQt5.QtCore import (
    QDateTime,
    QElapsedTimer,
    QLocale,
    QPointF,
    QRectF,
    QSize,
    Qt,
    QTimer,
    QTimeZone,
)
from PyQt5.QtGui import QColor, QKeySequence, QPainter, QPolygonF, QTransform
from PyQt5.QtWidgets import (
    QApplication,
    QButtonGroup,
    QComboBox,
    QFileDialog,
    QFrame,
    QGridLayout,
    QHBoxLayout,
    QLabel,
    QListWidget,
    QMessageBox,
    QProgressBar,
    QPushButton,
    QScrollArea,
    QShortcut,
    QSizePolicy,
    QSpinBox,
    QStackedWidget,
    QVBoxLayout,
    QWidget,
)


STYLE = """
QWidget {
    background-color: #FFFCEF;
    color: #3A0A14;
    font-family: "Segoe UI", "Noto Sans", Arial, sans-serif;
    font-size: 15px;
}
QFrame#displayCard {
    background-color: #80011F;
    border: none;
    border-radius: 22px;
}
QFrame#cityCard {
    background-color: #FFFFFF;
    border: 1px solid #EADFCB;
    border-radius: 18px;
}
QLabel {
    background: transparent;
}
QLabel#appTitle {
    color: #80011F;
    font-family: Georgia, "Times New Roman", serif;
    font-size: 24px;
    font-weight: 700;
}
QLabel#displayInfo {
    color: #F5E6D3;
    font-size: 17px;
}
QLabel#displayIcon {
    color: #FFFCEF;
    font-size: 26px;
}
QLabel#pageTitle {
    color: #80011F;
    font-family: Georgia, "Times New Roman", serif;
    font-size: 30px;
    font-weight: 700;
}
QLabel#mutedLabel {
    color: #8A6E6E;
}
QLabel#cityEmoji {
    font-size: 32px;
}
QLabel#cityName {
    font-size: 18px;
    font-weight: 600;
}
QLabel#cityTime {
    color: #80011F;
    font-size: 30px;
    font-weight: 300;
}
QPushButton {
    background-color: #F3EAD7;
    border: 1px solid #E4D6BC;
    border-radius: 14px;
    color: #80011F;
    font-size: 17px;
    font-weight: 600;
    padding: 12px 18px;
}
QPushButton:hover {
    background-color: #EBDDC2;
}
QPushButton:pressed {
    background-color: #E0CFAE;
}
QPushButton:disabled {
    background-color: #F7F1E3;
    border: 1px solid #EFE5D2;
    color: #CDBBA8;
}
QPushButton#startButton {
    background-color: #80011F;
    border: none;
    color: #FFFCEF;
}
QPushButton#startButton:hover {
    background-color: #9A0A2C;
}
QPushButton#stopButton {
    background-color: #3A0A14;
    border: none;
    color: #FFFCEF;
}
QPushButton#stopButton:hover {
    background-color: #551522;
}
QPushButton#startButton:disabled, QPushButton#stopButton:disabled {
    background-color: #F7F1E3;
    border: 1px solid #EFE5D2;
    color: #CDBBA8;
}
QPushButton#smallButton {
    font-size: 14px;
    padding: 8px 14px;
}
QPushButton#navButton {
    background-color: transparent;
    border: none;
    border-radius: 18px;
    color: #8A6E6E;
    font-size: 16px;
    padding: 10px 20px;
}
QPushButton#navButton:hover {
    color: #80011F;
}
QPushButton#navButton:checked {
    background-color: #80011F;
    color: #FFFCEF;
}
QFrame#navBar {
    background-color: #F3EAD7;
    border-radius: 22px;
}
QPushButton#removeButton {
    background-color: transparent;
    border: none;
    color: #B9A6A0;
    font-size: 14px;
    padding: 4px 8px;
}
QPushButton#removeButton:hover {
    color: #80011F;
}
QListWidget {
    background-color: #FFFFFF;
    border: 1px solid #EADFCB;
    border-radius: 14px;
    font-family: Consolas, "DejaVu Sans Mono", "Courier New", monospace;
    font-size: 16px;
    padding: 6px;
}
QListWidget::item {
    padding: 6px 8px;
    border-bottom: 1px solid #F3EAD7;
}
QComboBox {
    background-color: #FFFFFF;
    border: 1px solid #EADFCB;
    color: #3A0A14;
    border-radius: 10px;
    padding: 8px 10px;
    font-size: 16px;
}
QComboBox QAbstractItemView {
    background-color: #FFFFFF;
    selection-background-color: #80011F;
    selection-color: #FFFCEF;
}
QScrollArea {
    border: none;
}
QScrollBar:vertical {
    background: transparent;
    width: 8px;
}
QScrollBar::handle:vertical {
    background: #E4D6BC;
    border-radius: 4px;
}
QScrollBar::add-line:vertical, QScrollBar::sub-line:vertical {
    height: 0;
}
QSpinBox {
    background-color: #FFFFFF;
    border: 1px solid #EADFCB;
    color: #3A0A14;
    border-radius: 10px;
    padding: 8px 10px;
    font-size: 16px;
}
QProgressBar {
    background-color: #F3EAD7;
    border: none;
    border-radius: 5px;
    max-height: 10px;
}
QProgressBar::chunk {
    background-color: #80011F;
    border-radius: 5px;
}
"""


DATA_DIR = Path(__file__).resolve().parent
RECORD_FILE = DATA_DIR / "record.json"
SETTINGS_FILE = DATA_DIR / "settings.json"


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


def load_cities(default):
    cities = read_json(SETTINGS_FILE).get("cities")
    if isinstance(cities, list) and all(isinstance(city, str) for city in cities):
        return cities
    return list(default)


def save_cities(cities):
    data = read_json(SETTINGS_FILE)
    data["cities"] = list(cities)
    write_json(SETTINGS_FILE, data)


def format_stopwatch(ms):
    ms = max(0, int(ms))
    hours, rest = divmod(ms, 3_600_000)
    minutes, rest = divmod(rest, 60_000)
    seconds, rest = divmod(rest, 1000)
    return f"{hours:02d}:{minutes:02d}:{seconds:02d}.{rest // 10:02d}"


def format_countdown(ms):
    total_seconds = max(0, (int(ms) + 999) // 1000)
    hours, rest = divmod(total_seconds, 3600)
    minutes, seconds = divmod(rest, 60)
    return f"{hours:02d}:{minutes:02d}:{seconds:02d}"


WEEKDAYS = ["Monday", "Tuesday", "Wednesday", "Thursday", "Friday", "Saturday", "Sunday"]
MONTHS = ["January", "February", "March", "April", "May", "June", "July", "August", "September", "October", "November", "December"]


def format_clock(time, seconds=True):
    text = f"{time.hour():02d}:{time.minute():02d}"
    return f"{text}:{time.second():02d}" if seconds else text


def format_date(date, short=False):
    weekday = WEEKDAYS[date.dayOfWeek() - 1]
    month = MONTHS[date.month() - 1]
    if short:
        return f"{weekday[:3]} {date.day()} {month[:3]}"
    return f"{weekday} {date.day()} {month} {date.year()}"


def day_phase(hour):
    if 5 <= hour < 7:
        return "🌅", "Sunrise"
    if 7 <= hour < 17:
        return "☀️", "Daytime"
    if 17 <= hour < 19:
        return "🌇", "Sunset"
    return "🌙", "Night"


SEGMENTS = {
    "0": "abcdef",
    "1": "bc",
    "2": "abged",
    "3": "abgcd",
    "4": "fgbc",
    "5": "afgcd",
    "6": "afgedc",
    "7": "abc",
    "8": "abcdefg",
    "9": "abcdfg",
    "-": "g",
    " ": "",
}
REFERENCE_TEXT = "00:00:00.00"
CARD_HEIGHT = 250


class SegmentDisplay(QWidget):
    def __init__(self, text="00:00:00.00", color="#FFFCEF", parent=None):
        super().__init__(parent)
        self.text = text
        self.on_color = QColor(color)
        self.setSizePolicy(QSizePolicy.Expanding, QSizePolicy.Expanding)
        self.setMinimumSize(240, 70)

    def sizeHint(self):
        return QSize(640, 170)

    def setText(self, text):
        if text != self.text:
            self.text = text
            self.update()

    def setColor(self, color):
        self.on_color = QColor(color)
        self.update()

    def char_width(self, char, width):
        if char == ":":
            return width * 0.42
        if char == ".":
            return width * 0.34
        return width

    def units(self, text=None):
        text = REFERENCE_TEXT if text is None else text
        total = 0.0
        for index, char in enumerate(text):
            total += self.char_width(char, 1.0)
            if index:
                total += 0.2
        return total

    def paintEvent(self, event):
        painter = QPainter(self)
        painter.setRenderHint(QPainter.Antialiasing)
        painter.setPen(Qt.NoPen)
        margin = 12
        available_w = self.width() - margin * 2
        available_h = self.height() - margin * 2
        width = min(available_w / max(self.units(), 1.0), available_h / 1.8)
        height = width * 1.8
        total_w = self.units(self.text) * width
        x = (self.width() - total_w) / 2
        y = (self.height() - height) / 2
        painter.setTransform(QTransform().translate(self.width() / 2, self.height() / 2).shear(-0.08, 0).translate(-self.width() / 2, -self.height() / 2))
        off_color = QColor(self.on_color)
        off_color.setAlpha(28)
        for char in self.text:
            if char == ":":
                self.draw_colon(painter, x, y, width, height)
            elif char == ".":
                self.draw_dot(painter, x, y, width, height)
            else:
                self.draw_digit(painter, char, x, y, width, height, off_color)
            x += self.char_width(char, width) + width * 0.2
        painter.end()

    def draw_digit(self, painter, char, x, y, width, height, off_color):
        thickness = width * 0.17
        gap = thickness * 0.18
        left = x + thickness / 2
        right = x + width - thickness / 2
        top = y + thickness / 2
        middle = y + height / 2
        bottom = y + height - thickness / 2
        shapes = {
            "a": self.horizontal(top, left + gap, right - gap, thickness),
            "g": self.horizontal(middle, left + gap, right - gap, thickness),
            "d": self.horizontal(bottom, left + gap, right - gap, thickness),
            "f": self.vertical(left, top + gap, middle - gap, thickness),
            "b": self.vertical(right, top + gap, middle - gap, thickness),
            "e": self.vertical(left, middle + gap, bottom - gap, thickness),
            "c": self.vertical(right, middle + gap, bottom - gap, thickness),
        }
        lit = SEGMENTS.get(char, "")
        for name, polygon in shapes.items():
            painter.setBrush(self.on_color if name in lit else off_color)
            painter.drawPolygon(polygon)

    def horizontal(self, y, x0, x1, thickness):
        half = thickness / 2
        return QPolygonF([
            QPointF(x0, y),
            QPointF(x0 + half, y - half),
            QPointF(x1 - half, y - half),
            QPointF(x1, y),
            QPointF(x1 - half, y + half),
            QPointF(x0 + half, y + half),
        ])

    def vertical(self, x, y0, y1, thickness):
        half = thickness / 2
        return QPolygonF([
            QPointF(x, y0),
            QPointF(x + half, y0 + half),
            QPointF(x + half, y1 - half),
            QPointF(x, y1),
            QPointF(x - half, y1 - half),
            QPointF(x - half, y0 + half),
        ])

    def draw_colon(self, painter, x, y, width, height):
        size = width * 0.17
        center = x + width * 0.21
        painter.setBrush(self.on_color)
        for ratio in (0.3, 0.7):
            painter.drawRoundedRect(QRectF(center - size / 2, y + height * ratio - size / 2, size, size), size / 4, size / 4)

    def draw_dot(self, painter, x, y, width, height):
        size = width * 0.17
        center = x + width * 0.17
        painter.setBrush(self.on_color)
        painter.drawRoundedRect(QRectF(center - size / 2, y + height - size, size, size), size / 4, size / 4)


class DisplayCard(QFrame):
    def __init__(self, text, color="#FFFCEF", parent=None):
        super().__init__(parent)
        self.setObjectName("displayCard")
        self.setFixedHeight(CARD_HEIGHT)
        self.display = SegmentDisplay(text, color)
        self.icon = QLabel()
        self.icon.setObjectName("displayIcon")
        self.caption = QLabel()
        self.caption.setObjectName("displayInfo")

        caption_row = QHBoxLayout()
        caption_row.addStretch()
        caption_row.addWidget(self.icon)
        caption_row.addSpacing(8)
        caption_row.addWidget(self.caption)
        caption_row.addStretch()

        caption_host = QWidget()
        caption_host.setFixedHeight(40)
        caption_host.setStyleSheet("background: transparent;")
        caption_host.setLayout(caption_row)
        caption_row.setContentsMargins(0, 0, 0, 0)

        layout = QVBoxLayout(self)
        layout.setContentsMargins(20, 18, 20, 12)
        layout.setSpacing(6)
        layout.addWidget(self.display, 1)
        layout.addWidget(caption_host)


class StopwatchPage(QWidget):
    def __init__(self, parent=None):
        super().__init__(parent)
        self.elapsed_ms = 0
        self.clock = QElapsedTimer()
        self.running = False
        self.lap_times = []
        self.longest_ms = load_record()

        self.timer = QTimer(self)
        self.timer.setTimerType(Qt.PreciseTimer)
        self.timer.timeout.connect(self.update_display)

        self.build_ui()
        self.connect_signals()
        self.update_display()
        self.update_record_label()
        self.update_buttons()

    def build_ui(self):
        title = QLabel("Stopwatch")
        title.setObjectName("pageTitle")

        display_card = DisplayCard(format_stopwatch(0))
        display_card.icon.setText("🏆")
        self.display = display_card.display
        self.record_label = display_card.caption

        self.start_button = QPushButton("Start")
        self.start_button.setObjectName("startButton")
        self.stop_button = QPushButton("Stop")
        self.stop_button.setObjectName("stopButton")
        self.reset_button = QPushButton("Reset")
        self.lap_button = QPushButton("Lap")

        button_row = QHBoxLayout()
        button_row.setSpacing(10)
        for button in (self.start_button, self.stop_button, self.reset_button, self.lap_button):
            button.setFocusPolicy(Qt.NoFocus)
            button.setMinimumHeight(52)
            button_row.addWidget(button)

        laps_title = QLabel("Laps")
        laps_title.setObjectName("mutedLabel")
        self.lap_list = QListWidget()
        self.lap_list.setFocusPolicy(Qt.NoFocus)

        self.export_button = QPushButton("Export CSV")
        self.export_button.setObjectName("smallButton")
        self.clear_record_button = QPushButton("Clear Record")
        self.clear_record_button.setObjectName("smallButton")
        tools_row = QHBoxLayout()
        tools_row.addWidget(laps_title)
        tools_row.addStretch()
        for button in (self.export_button, self.clear_record_button):
            button.setFocusPolicy(Qt.NoFocus)
            tools_row.addWidget(button)

        layout = QVBoxLayout(self)
        layout.setContentsMargins(0, 0, 0, 0)
        layout.setSpacing(14)
        layout.addWidget(title)
        layout.addWidget(display_card)
        layout.addLayout(button_row)
        layout.addLayout(tools_row)
        layout.addWidget(self.lap_list, 2)

    def connect_signals(self):
        self.start_button.clicked.connect(self.start)
        self.stop_button.clicked.connect(self.stop)
        self.reset_button.clicked.connect(self.reset)
        self.lap_button.clicked.connect(self.lap)
        self.export_button.clicked.connect(self.export_laps)
        self.clear_record_button.clicked.connect(self.clear_record)

    def current_ms(self):
        if self.running:
            return self.elapsed_ms + self.clock.elapsed()
        return self.elapsed_ms

    def start(self):
        if self.running:
            return
        self.clock.start()
        self.running = True
        self.timer.start(10)
        self.update_buttons()

    def stop(self):
        if not self.running:
            return
        self.elapsed_ms += self.clock.elapsed()
        self.running = False
        self.timer.stop()
        self.update_display()
        self.check_record(self.elapsed_ms)
        self.update_buttons()

    def toggle(self):
        if self.running:
            self.stop()
        else:
            self.start()

    def reset(self):
        self.timer.stop()
        self.check_record(self.current_ms())
        self.running = False
        self.elapsed_ms = 0
        self.lap_times.clear()
        self.lap_list.clear()
        self.update_display()
        self.update_buttons()

    def lap(self):
        if not self.running:
            return
        total = self.current_ms()
        previous = self.lap_times[-1] if self.lap_times else 0
        self.lap_times.append(total)
        number = len(self.lap_times)
        self.lap_list.addItem(f"Lap {number:>2}    +{format_stopwatch(total - previous)}    {format_stopwatch(total)}")
        self.highlight_laps()
        self.lap_list.scrollToBottom()
        self.update_buttons()

    def lap_splits(self):
        splits = []
        previous = 0
        for total in self.lap_times:
            splits.append(total - previous)
            previous = total
        return splits

    def highlight_laps(self):
        splits = self.lap_splits()
        for row in range(self.lap_list.count()):
            self.lap_list.item(row).setForeground(QColor("#3A0A14"))
        if len(splits) < 2 or min(splits) == max(splits):
            return
        self.lap_list.item(splits.index(min(splits))).setForeground(QColor("#2E7D32"))
        self.lap_list.item(splits.index(max(splits))).setForeground(QColor("#C62828"))

    def update_display(self):
        self.display.setText(format_stopwatch(self.current_ms()))

    def check_record(self, ms):
        if ms > self.longest_ms:
            self.longest_ms = ms
            try:
                save_record(ms)
            except OSError as error:
                QMessageBox.warning(self, "Save failed", f"Could not save record: {error}")
            self.update_record_label()

    def update_record_label(self):
        self.record_label.setText(f"Longest Time: {format_stopwatch(self.longest_ms)}")

    def clear_record(self):
        answer = QMessageBox.question(self, "Clear Record", "Reset the longest time record to zero?")
        if answer != QMessageBox.Yes:
            return
        self.longest_ms = 0
        try:
            save_record(0)
        except OSError as error:
            QMessageBox.warning(self, "Save failed", f"Could not save record: {error}")
        self.update_record_label()

    def update_buttons(self):
        self.start_button.setEnabled(not self.running)
        self.stop_button.setEnabled(self.running)
        self.reset_button.setEnabled(self.running or self.current_ms() > 0)
        self.lap_button.setEnabled(self.running)
        self.export_button.setEnabled(bool(self.lap_times))

    def export_laps(self):
        if not self.lap_times:
            return
        default_name = f"laps_{datetime.now():%Y%m%d_%H%M%S}.csv"
        path, _ = QFileDialog.getSaveFileName(self, "Export Laps", default_name, "CSV Files (*.csv)")
        if not path:
            return
        try:
            with open(path, "w", newline="", encoding="utf-8-sig") as file:
                writer = csv.writer(file)
                writer.writerow(["Lap", "Split", "Total"])
                for number, (split, total) in enumerate(zip(self.lap_splits(), self.lap_times), start=1):
                    writer.writerow([number, format_stopwatch(split), format_stopwatch(total)])
        except OSError as error:
            QMessageBox.warning(self, "Export failed", f"Could not export laps: {error}")
            return
        QMessageBox.information(self, "Export complete", f"Saved {len(self.lap_times)} laps to:\n{path}")

    def save_state(self):
        self.check_record(self.current_ms())


CITIES = {
    "Bangkok": "Asia/Bangkok",
    "Tokyo": "Asia/Tokyo",
    "Seoul": "Asia/Seoul",
    "Beijing": "Asia/Shanghai",
    "Singapore": "Asia/Singapore",
    "New Delhi": "Asia/Kolkata",
    "Dubai": "Asia/Dubai",
    "Moscow": "Europe/Moscow",
    "Cairo": "Africa/Cairo",
    "Paris": "Europe/Paris",
    "Berlin": "Europe/Berlin",
    "London": "Europe/London",
    "São Paulo": "America/Sao_Paulo",
    "New York": "America/New_York",
    "Chicago": "America/Chicago",
    "Los Angeles": "America/Los_Angeles",
    "Honolulu": "Pacific/Honolulu",
    "Sydney": "Australia/Sydney",
    "Auckland": "Pacific/Auckland",
}
DEFAULT_CITIES = ["Tokyo", "London", "New York", "Sydney"]


def describe_offset(seconds):
    if seconds == 0:
        return "Same time"
    sign = "+" if seconds > 0 else "-"
    hours, rest = divmod(abs(seconds), 3600)
    minutes = rest // 60
    return f"{sign}{hours}h{minutes:02d}m" if minutes else f"{sign}{hours} hrs"


def describe_day(local_date, city_date):
    days = local_date.daysTo(city_date)
    if days == 0:
        return "Today"
    if days == 1:
        return "Tomorrow"
    if days == -1:
        return "Yesterday"
    return format_date(city_date, short=True)


class CityCard(QFrame):
    def __init__(self, name, zone_id, on_remove):
        super().__init__()
        self.setObjectName("cityCard")
        self.name = name
        self.zone = QTimeZone(zone_id.encode())

        self.emoji_label = QLabel()
        self.emoji_label.setObjectName("cityEmoji")
        name_label = QLabel(name)
        name_label.setObjectName("cityName")
        self.info_label = QLabel()
        self.info_label.setObjectName("mutedLabel")
        self.time_label = QLabel()
        self.time_label.setObjectName("cityTime")
        remove_button = QPushButton("✕")
        remove_button.setObjectName("removeButton")
        remove_button.setFocusPolicy(Qt.NoFocus)
        remove_button.setToolTip(f"Remove {name}")
        remove_button.clicked.connect(lambda: on_remove(name))

        text_column = QVBoxLayout()
        text_column.setSpacing(2)
        text_column.addWidget(name_label)
        text_column.addWidget(self.info_label)

        layout = QHBoxLayout(self)
        layout.setContentsMargins(16, 12, 10, 12)
        layout.addWidget(self.emoji_label)
        layout.addSpacing(8)
        layout.addLayout(text_column, 1)
        layout.addWidget(self.time_label)
        layout.addWidget(remove_button, 0, Qt.AlignTop)

    def refresh(self, now):
        city_time = now.toTimeZone(self.zone)
        emoji, phase = day_phase(city_time.time().hour())
        offset = self.zone.offsetFromUtc(now) - now.offsetFromUtc()
        day = describe_day(now.date(), city_time.date())
        self.emoji_label.setText(emoji)
        self.emoji_label.setToolTip(phase)
        self.info_label.setText(f"{day}, {describe_offset(offset)} · {phase}")
        self.time_label.setText(format_clock(city_time.time(), seconds=False))


class WorldClockPage(QWidget):
    def __init__(self, parent=None):
        super().__init__(parent)
        self.cities = [city for city in load_cities(DEFAULT_CITIES) if city in CITIES]
        self.cards = []

        self.build_ui()
        self.rebuild_cards()

        self.timer = QTimer(self)
        self.timer.timeout.connect(self.refresh)
        self.timer.start(1000)
        self.refresh()

    def build_ui(self):
        title = QLabel("World Clock")
        title.setObjectName("pageTitle")

        display_card = DisplayCard("00:00:00")
        self.display = display_card.display
        self.phase_emoji = display_card.icon
        self.date_label = display_card.caption

        self.city_combo = QComboBox()
        self.city_combo.setFocusPolicy(Qt.NoFocus)
        self.add_button = QPushButton("+ Add City")
        self.add_button.setObjectName("smallButton")
        self.add_button.setFocusPolicy(Qt.NoFocus)
        self.add_button.clicked.connect(self.add_city)
        add_row = QHBoxLayout()
        add_row.addWidget(self.city_combo, 1)
        add_row.addWidget(self.add_button)

        self.grid_host = QWidget()
        self.grid = QGridLayout(self.grid_host)
        self.grid.setContentsMargins(0, 0, 0, 0)
        self.grid.setSpacing(10)
        self.grid.setAlignment(Qt.AlignTop)
        scroll = QScrollArea()
        scroll.setWidgetResizable(True)
        scroll.setWidget(self.grid_host)

        layout = QVBoxLayout(self)
        layout.setContentsMargins(0, 0, 0, 0)
        layout.setSpacing(14)
        layout.addWidget(title)
        layout.addWidget(display_card)
        layout.addLayout(add_row)
        layout.addWidget(scroll, 3)

    def rebuild_cards(self):
        for card in self.cards:
            self.grid.removeWidget(card)
            card.deleteLater()
        self.cards = []
        for index, name in enumerate(self.cities):
            card = CityCard(name, CITIES[name], self.remove_city)
            self.grid.addWidget(card, index // 2, index % 2)
            self.cards.append(card)
        self.city_combo.clear()
        self.city_combo.addItems([name for name in CITIES if name not in self.cities])
        self.add_button.setEnabled(self.city_combo.count() > 0)
        self.refresh()

    def add_city(self):
        name = self.city_combo.currentText()
        if name and name not in self.cities:
            self.cities.append(name)
            self.save_and_rebuild()

    def remove_city(self, name):
        if name in self.cities:
            self.cities.remove(name)
            self.save_and_rebuild()

    def save_and_rebuild(self):
        try:
            save_cities(self.cities)
        except OSError:
            pass
        self.rebuild_cards()

    def refresh(self):
        now = QDateTime.currentDateTime()
        emoji, phase = day_phase(now.time().hour())
        self.display.setText(format_clock(now.time()))
        self.phase_emoji.setText(emoji)
        self.date_label.setText(f"{format_date(now.date())} · {phase}")
        for card in self.cards:
            card.refresh(now)


PRESETS = [("1 min", 60), ("3 min", 180), ("5 min", 300), ("10 min", 600), ("25 min", 1500)]
NORMAL_COLOR = "#FFFCEF"
ALERT_COLOR = "#FFC857"


class TimerPage(QWidget):
    def __init__(self, parent=None):
        super().__init__(parent)
        self.total_ms = 0
        self.remaining_ms = 0
        self.running = False
        self.clock = QElapsedTimer()
        self.flash_on = False
        self.flash_count = 0

        self.timer = QTimer(self)
        self.timer.setTimerType(Qt.PreciseTimer)
        self.timer.timeout.connect(self.tick)
        self.flash_timer = QTimer(self)
        self.flash_timer.timeout.connect(self.flash)

        self.build_ui()
        self.connect_signals()
        self.set_duration(300)

    def build_ui(self):
        title = QLabel("Timer")
        title.setObjectName("pageTitle")

        display_card = DisplayCard(format_countdown(0), NORMAL_COLOR)
        self.display = display_card.display
        self.icon = display_card.icon
        self.icon.setText("⏳")
        self.status_label = display_card.caption
        self.status_label.setText("Set a time and press Start")

        self.progress = QProgressBar()
        self.progress.setTextVisible(False)
        self.progress.setRange(0, 1000)

        self.hours = self.make_spin(23, "h")
        self.minutes = self.make_spin(59, "m")
        self.seconds = self.make_spin(59, "s")
        input_row = QHBoxLayout()
        input_row.addStretch()
        for spin in (self.hours, self.minutes, self.seconds):
            input_row.addWidget(spin)
        input_row.addStretch()

        preset_row = QHBoxLayout()
        self.preset_buttons = []
        for label, seconds in PRESETS:
            button = QPushButton(label)
            button.setObjectName("smallButton")
            button.setFocusPolicy(Qt.NoFocus)
            button.clicked.connect(lambda _, value=seconds: self.set_duration(value))
            self.preset_buttons.append(button)
            preset_row.addWidget(button)

        self.start_button = QPushButton("Start")
        self.start_button.setObjectName("startButton")
        self.pause_button = QPushButton("Pause")
        self.pause_button.setObjectName("stopButton")
        self.reset_button = QPushButton("Reset")
        button_row = QHBoxLayout()
        button_row.setSpacing(10)
        for button in (self.start_button, self.pause_button, self.reset_button):
            button.setFocusPolicy(Qt.NoFocus)
            button.setMinimumHeight(52)
            button_row.addWidget(button)

        layout = QVBoxLayout(self)
        layout.setContentsMargins(0, 0, 0, 0)
        layout.setSpacing(14)
        layout.addWidget(title)
        layout.addWidget(display_card)
        layout.addWidget(self.progress)
        layout.addLayout(input_row)
        layout.addLayout(preset_row)
        layout.addLayout(button_row)
        layout.addStretch(1)

    def make_spin(self, maximum, suffix):
        spin = QSpinBox()
        spin.setLocale(QLocale(QLocale.English, QLocale.UnitedStates))
        spin.setRange(0, maximum)
        spin.setSuffix(f" {suffix}")
        spin.setAlignment(Qt.AlignCenter)
        spin.setMinimumWidth(90)
        return spin

    def connect_signals(self):
        self.start_button.clicked.connect(self.start)
        self.pause_button.clicked.connect(self.pause)
        self.reset_button.clicked.connect(self.reset)
        for spin in (self.hours, self.minutes, self.seconds):
            spin.valueChanged.connect(self.inputs_changed)

    def input_seconds(self):
        return self.hours.value() * 3600 + self.minutes.value() * 60 + self.seconds.value()

    def set_duration(self, seconds):
        if self.running:
            return
        for spin, value in zip((self.hours, self.minutes, self.seconds), (seconds // 3600, seconds % 3600 // 60, seconds % 60)):
            spin.blockSignals(True)
            spin.setValue(value)
            spin.blockSignals(False)
        self.inputs_changed()

    def inputs_changed(self):
        if self.running:
            return
        self.stop_flash()
        self.total_ms = self.input_seconds() * 1000
        self.remaining_ms = self.total_ms
        self.status_label.setText("Set a time and press Start")
        self.refresh()

    def current_remaining(self):
        if self.running:
            return max(0, self.remaining_ms - self.clock.elapsed())
        return self.remaining_ms

    def start(self):
        if self.running:
            return
        if self.remaining_ms <= 0:
            self.inputs_changed()
        if self.remaining_ms <= 0:
            self.status_label.setText("Please set a time first")
            return
        self.stop_flash()
        self.clock.start()
        self.running = True
        self.timer.start(50)
        self.status_label.setText("Counting down...")
        self.refresh()

    def pause(self):
        if not self.running:
            return
        self.remaining_ms = self.current_remaining()
        self.running = False
        self.timer.stop()
        self.status_label.setText("Paused")
        self.refresh()

    def toggle(self):
        if self.running:
            self.pause()
        else:
            self.start()

    def reset(self):
        self.timer.stop()
        self.running = False
        self.stop_flash()
        self.remaining_ms = self.total_ms
        self.status_label.setText("Set a time and press Start")
        self.refresh()

    def tick(self):
        if self.current_remaining() <= 0:
            self.finish()
            return
        self.refresh()

    def finish(self):
        self.timer.stop()
        self.running = False
        self.remaining_ms = 0
        self.status_label.setText("Time's up!")
        self.icon.setText("⏰")
        QApplication.beep()
        self.flash_count = 0
        self.flash_timer.start(400)
        self.refresh()

    def flash(self):
        self.flash_on = not self.flash_on
        self.display.setColor(ALERT_COLOR if self.flash_on else NORMAL_COLOR)
        self.flash_count += 1
        if self.flash_count % 4 == 0 and self.flash_count <= 12:
            QApplication.beep()
        if self.flash_count >= 20:
            self.flash_timer.stop()
            self.display.setColor(ALERT_COLOR)

    def stop_flash(self):
        self.icon.setText("⏳")
        self.flash_timer.stop()
        self.flash_on = False
        self.display.setColor(NORMAL_COLOR)

    def refresh(self):
        remaining = self.current_remaining()
        self.display.setText(format_countdown(remaining))
        ratio = remaining / self.total_ms if self.total_ms else 0
        self.progress.setValue(int(ratio * 1000))
        editable = not self.running
        for widget in (self.hours, self.minutes, self.seconds, *self.preset_buttons):
            widget.setEnabled(editable)
        self.start_button.setEnabled(not self.running)
        self.start_button.setText("Resume" if 0 < self.remaining_ms < self.total_ms and not self.running else "Start")
        self.pause_button.setEnabled(self.running)
        self.reset_button.setEnabled(self.running or self.remaining_ms != self.total_ms)


class ClockApp(QWidget):
    def __init__(self):
        super().__init__()
        self.setWindowTitle("Clock")
        self.setStyleSheet(STYLE)
        self.resize(820, 760)
        self.setMinimumSize(720, 640)

        self.world_page = WorldClockPage()
        self.stopwatch_page = StopwatchPage()
        self.timer_page = TimerPage()

        self.build_ui()
        self.create_shortcuts()
        self.show_page(1)

    def build_ui(self):
        app_title = QLabel("🕒  Clock")
        app_title.setObjectName("appTitle")

        self.stack = QStackedWidget()
        self.nav_group = QButtonGroup(self)
        self.nav_group.setExclusive(True)
        nav_bar = QFrame()
        nav_bar.setObjectName("navBar")
        nav_layout = QHBoxLayout(nav_bar)
        nav_layout.setContentsMargins(6, 6, 6, 6)
        nav_layout.setSpacing(4)
        pages = [
            ("🌍  World Clock", self.world_page),
            ("⏱  Stopwatch", self.stopwatch_page),
            ("⏳  Timer", self.timer_page),
        ]
        for index, (label, page) in enumerate(pages):
            button = QPushButton(label)
            button.setObjectName("navButton")
            button.setCheckable(True)
            button.setFocusPolicy(Qt.NoFocus)
            self.nav_group.addButton(button, index)
            nav_layout.addWidget(button)
            self.stack.addWidget(page)
        self.nav_group.buttonClicked[int].connect(self.show_page)

        header = QHBoxLayout()
        header.addWidget(app_title)
        header.addStretch()
        header.addWidget(nav_bar)

        self.hint_label = QLabel()
        self.hint_label.setObjectName("mutedLabel")
        self.hint_label.setAlignment(Qt.AlignCenter)

        layout = QVBoxLayout(self)
        layout.setContentsMargins(24, 20, 24, 16)
        layout.setSpacing(16)
        layout.addLayout(header)
        layout.addWidget(self.stack, 1)
        layout.addWidget(self.hint_label)

    def create_shortcuts(self):
        QShortcut(QKeySequence(Qt.Key_Space), self, activated=self.toggle_current)
        QShortcut(QKeySequence(Qt.Key_R), self, activated=self.reset_current)
        QShortcut(QKeySequence(Qt.Key_L), self, activated=self.lap_current)
        QShortcut(QKeySequence("Ctrl+S"), self, activated=self.export_current)
        for index in range(3):
            QShortcut(QKeySequence(f"Ctrl+{index + 1}"), self, activated=lambda page=index: self.show_page(page))

    def show_page(self, index):
        self.stack.setCurrentIndex(index)
        self.nav_group.button(index).setChecked(True)
        hints = [
            "Ctrl+1 / Ctrl+2 / Ctrl+3 = switch page",
            "Space = Start/Stop   L = Lap   R = Reset   Ctrl+S = Export",
            "Space = Start/Pause   R = Reset",
        ]
        self.hint_label.setText(hints[index])

    def current_page(self):
        return self.stack.currentWidget()

    def toggle_current(self):
        page = self.current_page()
        if hasattr(page, "toggle"):
            page.toggle()

    def reset_current(self):
        page = self.current_page()
        if hasattr(page, "reset"):
            page.reset()

    def lap_current(self):
        if self.current_page() is self.stopwatch_page:
            self.stopwatch_page.lap()

    def export_current(self):
        if self.current_page() is self.stopwatch_page:
            self.stopwatch_page.export_laps()

    def closeEvent(self, event):
        self.stopwatch_page.save_state()
        super().closeEvent(event)


def main():
    QLocale.setDefault(QLocale(QLocale.English, QLocale.UnitedStates))
    app = QApplication(sys.argv)
    app.setApplicationName("Clock")
    window = ClockApp()
    window.show()
    sys.exit(app.exec_())


if __name__ == "__main__":
    main()