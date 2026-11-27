import csv
import os
import matplotlib.pyplot as plt
from matplotlib.backends.backend_qtagg import FigureCanvasQTAgg as FigureCanvas
from PySide6.QtWidgets import QWidget, QHBoxLayout, QVBoxLayout, QComboBox, QPushButton

class GraphWindow(QWidget):
    def __init__(self, main_window):
        super().__init__()
        self.main_window = main_window
        self.setupUI()

    def setupUI(self):
        self.setWindowTitle("Graph Window")
        self.resize(550, 380)

        main_layout = QHBoxLayout(self)
     
        self.figure, self.ax = plt.subplots()
        self.canvas = FigureCanvas(self.figure)
        self.setup_axes()
        main_layout.addWidget(self.canvas, stretch=3)
                
        controls_layout = QVBoxLayout()

        self.body_combo = QComboBox()
        self.body_combo.addItems(["Body 1", "Body 2", "Both"])

        self.draw_btn = QPushButton("Draw")
        self.draw_btn.clicked.connect(self.draw_graph)

        self.clear_btn = QPushButton("Clear")
        self.clear_btn.clicked.connect(self.clear_graph)

        self.export_btn = QPushButton("Export to CSV")
        self.export_btn.clicked.connect(self.export_to_csv)

        controls_layout.addWidget(self.body_combo)
        controls_layout.addWidget(self.draw_btn)
        controls_layout.addWidget(self.clear_btn)
        controls_layout.addWidget(self.export_btn)
        controls_layout.addStretch()

        main_layout.addLayout(controls_layout, stretch=1)

    def setup_axes(self):
        self.ax.set_xlabel("Time (s)")
        self.ax.set_ylabel("Temperature (°C)")
        self.ax.grid(True, linestyle="--", alpha=0.5)
        self.figure.tight_layout()

    def draw_graph(self):
        times = self.main_window.time_history
        t1 = self.main_window.body1_temp_history
        t2 = self.main_window.body2_temp_history

        if not times:
            return
        selection = self.body_combo.currentText()

        if selection == "Body 1":
            self.ax.plot(times, t1, color="red", label="Body 1")
        elif selection == "Body 2":
            self.ax.plot(times, t2, color="blue", label="Body 2")
        elif selection == "Both":
            self.ax.plot(times, t1, color="red", label="Body 1")
            self.ax.plot(times, t2, color="blue", label="Body 2")

        self.ax.legend()
        self.figure.tight_layout()
        self.canvas.draw()

    def clear_graph(self):
        self.ax.clear()
        self.setup_axes()
        self.canvas.draw()

    def export_to_csv(self):
        times = self.main_window.time_history
        t1 = self.main_window.body1_temp_history
        t2 = self.main_window.body2_temp_history

        if not times:
            return
        filename = "heat_transfer_data.csv"
        with open(filename, mode="w", newline="", encoding="utf-8-sig") as file:
            writer = csv.writer(file)
            writer.writerow(["Time (s)", "Body 1 Temp (°C)", "Body 2 Temp (°C)"])
            for time_val, temp1_val, temp2_val in zip(times, t1, t2):
                writer.writerow([round(time_val, 2), round(temp1_val, 2), round(temp2_val, 2)])
        os.startfile(filename)