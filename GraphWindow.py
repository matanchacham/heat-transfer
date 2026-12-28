from PySide6.QtWidgets import (QApplication, QWidget, QVBoxLayout, QHBoxLayout, QComboBox,
                               QPushButton, QFileDialog)
from PySide6.QtGui import QDesktopServices
from PySide6.QtCore import QUrl
from matplotlib.backends.backend_qtagg import FigureCanvasQTAgg, NavigationToolbar2QT
from matplotlib.figure import Figure


class GraphWindow(QWidget):

    def __init__(self, main_window):
        super().__init__()
        self.main_window = main_window
        self.initUI()

    def initUI(self):
        self.setWindowTitle("Graphs")
        self.setGeometry(150, 150, 700, 520)

        self.figure = Figure()
        self.canvas = FigureCanvasQTAgg(self.figure)
        self.toolbar = NavigationToolbar2QT(self.canvas, self)
        self.ax = self.figure.add_subplot(111)
        self.set_labels()

        self.body_combo = QComboBox()
        self.body_combo.addItems(["Body 1", "Body 2"])

        self.plot_button = QPushButton("Plot Temperature")
        self.plot_button.clicked.connect(self.plot_clicked)

        self.clear_button = QPushButton("Clear All")
        self.clear_button.clicked.connect(self.clear_clicked)

        self.export_button = QPushButton("Export to csv")
        self.export_button.clicked.connect(self.export_clicked)

        buttons_layout = QHBoxLayout()
        buttons_layout.addWidget(self.body_combo)
        buttons_layout.addWidget(self.plot_button)
        buttons_layout.addWidget(self.clear_button)
        buttons_layout.addWidget(self.export_button)

        layout = QVBoxLayout()
        layout.addWidget(self.toolbar)
        layout.addWidget(self.canvas)
        layout.addLayout(buttons_layout)
        self.setLayout(layout)

    def set_labels(self):
        self.ax.set_xlabel("Time [s]")
        self.ax.set_ylabel("Temperature [°C]")
        self.ax.grid(True)

    def plot_clicked(self):
        if self.body_combo.currentText() == "Body 1":
            self.ax.plot(self.main_window.time_list, self.main_window.body1_temperatures, label="Body 1")
        else:
            self.ax.plot(self.main_window.time_list, self.main_window.body2_temperatures, label="Body 2")
        self.ax.legend()
        self.figure.tight_layout()
        self.canvas.draw()

    def clear_clicked(self):
        self.ax.clear()
        self.set_labels()
        self.canvas.draw()

    def export_clicked(self):
        filename, _ = QFileDialog.getSaveFileName(self, "Export to csv", "heat_transfer.csv", "CSV Files (*.csv)")
        if filename == "":
            return

        with open(filename, 'w') as f:
            f.write("time,temp1,temp2\n")
            for i in range(len(self.main_window.time_list)):
                f.write(f"{self.main_window.time_list[i]},{self.main_window.body1_temperatures[i]},{self.main_window.body2_temperatures[i]}\n")

        QDesktopServices.openUrl(QUrl.fromLocalFile(filename))


if __name__ == "__main__":
    app = QApplication()

    with open("style.qss") as f:
        app.setStyleSheet(f.read())

    window = GraphWindow(None)
    window.show()
    app.exec()