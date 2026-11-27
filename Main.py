import sys
from PySide6.QtWidgets import QApplication, QWidget, QVBoxLayout, QHBoxLayout, QGridLayout,QLabel, QSlider, QDoubleSpinBox, QPushButton, QFrame
from PySide6.QtCore import Qt

from GraphWindow import GraphWindow
from About import AboutWindow


class HeatTransfer(QWidget):
    def __init__(self):
        super().__init__()
        self.graph_window = GraphWindow(self)
        self.about_window = AboutWindow()
        self.setupUI()

    def setupUI(self):
        self.setWindowTitle("Heat Transfer")
        self.resize(620, 380)

        main_layout = QVBoxLayout(self)
        
        top_layout = QHBoxLayout()

        self.slider_1 = QSlider(Qt.Vertical)
        self.slider_1.setRange(0, 200)
        self.slider_1.setValue(200)

        self.body_1_frame = QFrame()
        self.body_1_frame.setFixedSize(100, 140)
        self.body_1_frame.setStyleSheet("background-color: red; border-radius: 6px;")

        middle_top_layout = QVBoxLayout()
        middle_top_layout.addStretch()

        self.cond_label = QLabel("Conductivity")
        self.cond_label.setAlignment(Qt.AlignCenter)

        self.cond_spin = QDoubleSpinBox()
        self.cond_spin.setRange(0.01, 100.0)
        self.cond_spin.setValue(1.00)
        self.cond_spin.setSuffix(" J/s°C")

        self.bridge_frame = QFrame()
        self.bridge_frame.setFixedHeight(25)
        self.bridge_frame.setStyleSheet("background-color: #a0a0a0;")

        middle_top_layout.addWidget(self.cond_label)
        middle_top_layout.addWidget(self.cond_spin)
        middle_top_layout.addSpacing(15)
        middle_top_layout.addWidget(self.bridge_frame)
        middle_top_layout.addStretch()

        self.body_2_frame = QFrame()
        self.body_2_frame.setFixedSize(100, 140)
        self.body_2_frame.setStyleSheet("background-color: black; border-radius: 6px;")

        self.slider_2 = QSlider(Qt.Vertical)
        self.slider_2.setRange(0, 200)
        self.slider_2.setValue(0)

        top_layout.addWidget(self.slider_1)
        top_layout.addSpacing(10)
        top_layout.addWidget(self.body_1_frame)
        top_layout.addLayout(middle_top_layout)
        top_layout.addWidget(self.body_2_frame)
        top_layout.addSpacing(10)
        top_layout.addWidget(self.slider_2)

        main_layout.addLayout(top_layout)
        main_layout.addSpacing(20)

        bottom_layout = QHBoxLayout()

        left_grid = QGridLayout()
        self.temp_1_label = QLabel("200.0 °C")
        self.temp_1_label.setFrameStyle(QFrame.Panel | QFrame.Sunken)
        self.temp_1_label.setAlignment(Qt.AlignCenter)

        self.mass_1_spin = QDoubleSpinBox()
        self.mass_1_spin.setRange(0.01, 1000.0)
        self.mass_1_spin.setValue(10.00)
        self.mass_1_spin.setSuffix(" kg")

        self.hcap_1_spin = QDoubleSpinBox()
        self.hcap_1_spin.setRange(0.01, 100.0)
        self.hcap_1_spin.setValue(0.48)
        self.hcap_1_spin.setSuffix(" J/kg°C")

        left_grid.addWidget(QLabel("Temp."), 0, 0)
        left_grid.addWidget(self.temp_1_label, 0, 1)
        left_grid.addWidget(QLabel("Mass"), 1, 0)
        left_grid.addWidget(self.mass_1_spin, 1, 1)
        left_grid.addWidget(QLabel("H. Cap."), 2, 0)
        left_grid.addWidget(self.hcap_1_spin, 2, 1)

        center_buttons = QVBoxLayout()
        self.start_btn = QPushButton("Start")
        self.start_btn.setCheckable(True)

        self.graphs_btn = QPushButton("Graphs")
        self.graphs_btn.clicked.connect(self.graph_window.show)

        self.about_btn = QPushButton("About")
        self.about_btn.clicked.connect(self.about_window.show)

        center_buttons.addWidget(self.start_btn)
        center_buttons.addWidget(self.graphs_btn)
        center_buttons.addWidget(self.about_btn)
        
        right_grid = QGridLayout()
        self.temp_2_label = QLabel("0.0 °C")
        self.temp_2_label.setFrameStyle(QFrame.Panel | QFrame.Sunken)
        self.temp_2_label.setAlignment(Qt.AlignCenter)

        self.mass_2_spin = QDoubleSpinBox()
        self.mass_2_spin.setRange(0.01, 1000.0)
        self.mass_2_spin.setValue(10.00)
        self.mass_2_spin.setSuffix(" kg")

        self.hcap_2_spin = QDoubleSpinBox()
        self.hcap_2_spin.setRange(0.01, 100.0)
        self.hcap_2_spin.setValue(0.48)
        self.hcap_2_spin.setSuffix(" J/kg°C")

        right_grid.addWidget(self.temp_2_label, 0, 0)
        right_grid.addWidget(QLabel("Temp."), 0, 1)
        right_grid.addWidget(self.mass_2_spin, 1, 0)
        right_grid.addWidget(QLabel("Mass"), 1, 1)
        right_grid.addWidget(self.hcap_2_spin, 2, 0)
        right_grid.addWidget(QLabel("H. Cap."), 2, 1)

        bottom_layout.addLayout(left_grid)
        bottom_layout.addSpacing(20)
        bottom_layout.addLayout(center_buttons)
        bottom_layout.addSpacing(20)
        bottom_layout.addLayout(right_grid)

        main_layout.addLayout(bottom_layout)


if __name__ == "__main__":
    app = QApplication(sys.argv)
    window = HeatTransfer()
    window.show()
    sys.exit(app.exec())