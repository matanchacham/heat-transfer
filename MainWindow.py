from PySide6.QtWidgets import (QApplication, QWidget, QLabel, QPushButton, QSlider,
                               QDoubleSpinBox, QComboBox)
from PySide6.QtCore import Qt, QTimer
from About import AboutWindow
from Body import Body
from GraphWindow import GraphWindow


class MainWindow(QWidget):

    def __init__(self):
        super().__init__()
        self.body1 = None
        self.body2 = None
        self.dt = 0.01
        self.counter = 0
        self.time_list = []
        self.body1_temperatures = []
        self.body2_temperatures = []
        self.materials = {"Copper": 385, "Aluminum": 897, "Iron": 449, "Water": 4186}
        self.particle_positions = [0, 37, 74, 111, 148, 185]
        self.about_window = AboutWindow()
        self.graph_window = GraphWindow(self)
        self.timer = QTimer()
        self.timer.timeout.connect(self.timer_method)
        self.initUI()

    def initUI(self):
        self.setWindowTitle("Heat Transfer")
        self.setGeometry(100, 100, 620, 460)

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

        self.particles = []
        for position in self.particle_positions:
            particle = QLabel(self)
            particle.setGeometry(195 + position, 126, 8, 8)
            particle.setStyleSheet("background-color: #f97316; border-radius: 4px;")
            self.particles.append(particle)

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
        self.left_temp_output.setRange(0, 10000)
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

        left_material_label = QLabel("Material", self)
        left_material_label.setGeometry(30, 360, 60, 30)
        self.left_material_combo = QComboBox(self)
        self.left_material_combo.setGeometry(90, 360, 125, 30)
        self.left_material_combo.addItems(["Custom", "Copper", "Aluminum", "Iron", "Water"])
        self.left_material_combo.currentTextChanged.connect(self.left_material_changed)

        left_heater_label = QLabel("Heater", self)
        left_heater_label.setGeometry(30, 400, 60, 30)
        self.left_heater_input = QDoubleSpinBox(self)
        self.left_heater_input.setGeometry(90, 400, 125, 30)
        self.left_heater_input.setRange(0, 1000)
        self.left_heater_input.setValue(0)
        self.left_heater_input.setSuffix(" W")

        right_temp_label = QLabel("Temp.", self)
        right_temp_label.setGeometry(535, 240, 60, 30)
        self.right_temp_output = QDoubleSpinBox(self)
        self.right_temp_output.setGeometry(405, 240, 125, 30)
        self.right_temp_output.setRange(0, 10000)
        self.right_temp_output.setDecimals(1)
        self.right_temp_output.setSuffix(" °C")
        self.right_temp_output.setReadOnly(True)
        self.right_temp_output.setButtonSymbols(QDoubleSpinBox.ButtonSymbols.NoButtons)
        self.right_temp_output.setObjectName("readOnly")

        right_mass_label = QLabel("Mass", self)
        right_mass_label.setGeometry(535, 280, 60, 30)
        self.right_mass_input = QDoubleSpinBox(self)
        self.right_mass_input.setGeometry(405, 280, 125, 30)
        self.right_mass_input.setRange(0.01, 10000)
        self.right_mass_input.setValue(10.0)
        self.right_mass_input.setSuffix(" kg")

        right_capacity_label = QLabel("H. Cap.", self)
        right_capacity_label.setGeometry(535, 320, 60, 30)
        self.right_capacity_input = QDoubleSpinBox(self)
        self.right_capacity_input.setGeometry(405, 320, 125, 30)
        self.right_capacity_input.setRange(0.01, 10000)
        self.right_capacity_input.setValue(0.4)
        self.right_capacity_input.setSuffix(" J/kg°C")

        right_material_label = QLabel("Material", self)
        right_material_label.setGeometry(535, 360, 60, 30)
        self.right_material_combo = QComboBox(self)
        self.right_material_combo.setGeometry(405, 360, 125, 30)
        self.right_material_combo.addItems(["Custom", "Copper", "Aluminum", "Iron", "Water"])
        self.right_material_combo.currentTextChanged.connect(self.right_material_changed)

        right_heater_label = QLabel("Heater", self)
        right_heater_label.setGeometry(535, 400, 60, 30)
        self.right_heater_input = QDoubleSpinBox(self)
        self.right_heater_input.setGeometry(405, 400, 125, 30)
        self.right_heater_input.setRange(0, 1000)
        self.right_heater_input.setValue(0)
        self.right_heater_input.setSuffix(" W")

        self.start_button = QPushButton("Start", self)
        self.start_button.setGeometry(250, 240, 120, 40)
        self.start_button.setCheckable(True)
        self.start_button.setObjectName("startButton")
        self.start_button.toggled.connect(self.start_stop_button_method)

        self.graphs_button = QPushButton("Graphs", self)
        self.graphs_button.setGeometry(250, 295, 120, 35)
        self.graphs_button.clicked.connect(self.graphs_clicked)

        self.about_button = QPushButton("About", self)
        self.about_button.setGeometry(250, 345, 120, 35)
        self.about_button.setObjectName("aboutButton")
        self.about_button.clicked.connect(self.about_clicked)

        self.speed_label = QLabel("Speed x1", self)
        self.speed_label.setGeometry(250, 390, 120, 20)
        self.speed_label.setAlignment(Qt.AlignmentFlag.AlignCenter)

        self.speed_slider = QSlider(Qt.Orientation.Horizontal, self)
        self.speed_slider.setGeometry(250, 412, 120, 25)
        self.speed_slider.setRange(1, 10)
        self.speed_slider.setValue(1)
        self.speed_slider.valueChanged.connect(self.speed_changed)

    def left_temperature_changed(self, value):
        red = int(value / 200 * 255)
        self.left_body.setStyleSheet(f"background-color: rgb({red}, 0, 0);")
        self.left_temp_output.setValue(value)

    def right_temperature_changed(self, value):
        red = int(value / 200 * 255)
        self.right_body.setStyleSheet(f"background-color: rgb({red}, 0, 0);")
        self.right_temp_output.setValue(value)

    def left_material_changed(self, text):
        if text != "Custom":
            self.left_capacity_input.setValue(self.materials[text])

    def right_material_changed(self, text):
        if text != "Custom":
            self.right_capacity_input.setValue(self.materials[text])

    def speed_changed(self, value):
        self.speed_label.setText(f"Speed x{value}")

    def start_stop_button_method(self, checked):
        if checked:
            self.start_button.setText("Stop")
            self.body1 = Body(self.left_mass_input.value(), self.left_capacity_input.value(), self.left_slider.value())
            self.body2 = Body(self.right_mass_input.value(), self.right_capacity_input.value(), self.right_slider.value())
            self.counter = 0
            self.time_list = []
            self.body1_temperatures = []
            self.body2_temperatures = []
            self.timer.start(10)
        else:
            self.start_button.setText("Start")
            self.timer.stop()

    def simulation_step(self):
        self.time_list.append(self.counter * self.dt)
        self.body1_temperatures.append(self.body1.temperature)
        self.body2_temperatures.append(self.body2.temperature)
        self.counter += 1
        I1 = self.conductivity_input.value() * (self.body2.temperature - self.body1.temperature)
        I2 = self.conductivity_input.value() * (self.body1.temperature - self.body2.temperature)
        Q1 = (I1 + self.left_heater_input.value()) * self.dt
        Q2 = (I2 + self.right_heater_input.value()) * self.dt
        T1 = self.body1.heat_add(Q1)
        T2 = self.body2.heat_add(Q2)
        return T1, T2

    def timer_method(self):
        for step in range(self.speed_slider.value()):
            T1, T2 = self.simulation_step()

        self.left_slider.setValue(int(T1))
        self.left_temp_output.setValue(T1)
        self.right_slider.setValue(int(T2))
        self.right_temp_output.setValue(T2)
        self.move_particles(T1, T2)

        no_heaters = self.left_heater_input.value() == 0 and self.right_heater_input.value() == 0
        if abs(T1 - T2) < 0.1 and no_heaters:
            self.start_button.setChecked(False)

    def move_particles(self, T1, T2):
        step = (T1 - T2) * 0.05 * self.speed_slider.value()
        step = max(-8, min(8, step))
        for i in range(len(self.particles)):
            self.particle_positions[i] = (self.particle_positions[i] + step) % 222
            self.particles[i].move(195 + int(self.particle_positions[i]), 126)

    def graphs_clicked(self):
        self.graph_window.show()

    def about_clicked(self):
        self.about_window.show()

    def closeEvent(self, event):
        self.about_window.close()
        self.graph_window.close()


if __name__ == "__main__":
    app = QApplication()

    with open("style.qss") as f:
        app.setStyleSheet(f.read())

    window = MainWindow()
    window.show()
    app.exec()