from PySide6.QtWidgets import (QApplication, QWidget, QLabel, QPushButton, QSlider,
                               QDoubleSpinBox)
from PySide6.QtCore import Qt, QTimer
from About import AboutWindow


class MainWindow(QWidget):

    def __init__(self):
        super().__init__()
        self.about_window = AboutWindow()
        self.timer = QTimer()
        self.timer.timeout.connect(self.timer_method)
        self.initUI()

    def initUI(self):
        self.setWindowTitle("Heat Transfer")
        self.setGeometry(100, 100, 620, 420)

        self.left_slider = QSlider(Qt.Orientation.Vertical, self)
        self.left_slider.setGeometry(30, 40, 30, 180)
        self.left_slider.setRange(0, 200)
        self.left_slider.valueChanged.connect(self.left_temperature_changed)

        self.left_body = QLabel(self)
        self.left_body.setGeometry(75, 40, 120, 180)
        self.left_body.setObjectName("body")
        self.left_body.setStyleSheet("background-color: rgb(0, 0, 0);")

        self.right_body = QLabel(self)
        self.right_body.setGeometry(425, 40, 120, 180)
        self.right_body.setObjectName("body")
        self.right_body.setStyleSheet("background-color: rgb(0, 0, 0);")

        self.right_slider = QSlider(Qt.Orientation.Vertical, self)
        self.right_slider.setGeometry(560, 40, 30, 180)
        self.right_slider.setRange(0, 200)
        self.right_slider.valueChanged.connect(self.right_temperature_changed)

        self.conductor = QLabel(self)
        self.conductor.setGeometry(195, 115, 230, 30)
        self.conductor.setObjectName("conductor")

        conductivity_label = QLabel("Conductivity", self)
        conductivity_label.setGeometry(250, 40, 120, 25)
        conductivity_label.setAlignment(Qt.AlignmentFlag.AlignCenter)

        self.conductivity_input = QDoubleSpinBox(self)
        self.conductivity_input.setGeometry(250, 65, 120, 30)
        self.conductivity_input.setRange(0.01, 1000)
        self.conductivity_input.setValue(1.0)
        self.conductivity_input.setSuffix(" J/s°C")

        left_temp_label = QLabel("Temp.", self)
        left_temp_label.setGeometry(30, 240, 60, 30)
        self.left_temp_output = QDoubleSpinBox(self)
        self.left_temp_output.setGeometry(90, 240, 125, 30)
        self.left_temp_output.setRange(0, 200)
        self.left_temp_output.setDecimals(1)
        self.left_temp_output.setSuffix(" °C")
        self.left_temp_output.setReadOnly(True)
        self.left_temp_output.setButtonSymbols(QDoubleSpinBox.ButtonSymbols.NoButtons)
        self.left_temp_output.setObjectName("readOnly")

        left_mass_label = QLabel("Mass", self)
        left_mass_label.setGeometry(30, 280, 60, 30)
        self.left_mass_input = QDoubleSpinBox(self)
        self.left_mass_input.setGeometry(90, 280, 125, 30)
        self.left_mass_input.setRange(0.01, 10000)
        self.left_mass_input.setValue(10.0)
        self.left_mass_input.setSuffix(" kg")

        left_capacity_label = QLabel("H. Cap.", self)
        left_capacity_label.setGeometry(30, 320, 60, 30)
        self.left_capacity_input = QDoubleSpinBox(self)
        self.left_capacity_input.setGeometry(90, 320, 125, 30)
        self.left_capacity_input.setRange(0.01, 10000)
        self.left_capacity_input.setValue(0.4)
        self.left_capacity_input.setSuffix(" J/kg°C")

        right_temp_label = QLabel("Temp.", self)
        right_temp_label.setGeometry(535, 240, 60, 30)
        self.right_temp_output = QDoubleSpinBox(self)
        self.right_temp_output.setGeometry(405, 240,