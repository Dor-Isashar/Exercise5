import sys
from PySide6.QtWidgets import QApplication, QWidget, QVBoxLayout, QHBoxLayout, QGridLayout,QLabel, QSlider, QDoubleSpinBox, QPushButton, QFrame,QCheckBox, QComboBox
from PySide6.QtCore import Qt, QTimer

from GraphWindow import GraphWindow
from About import AboutWindow
from Body import Body

class HeatTransfer(QWidget):
    def __init__(self):
        super().__init__()
        self.graph_window = GraphWindow(self)
        self.about_window = AboutWindow()
        
        self.materials = {
            "Custom": None,
            "Iron": 0.45,
            "Copper": 0.39,
            "Aluminum": 0.90,
            "Water": 4.18,
            "Gold": 0.13
        }
        
        self.body_1 = None
        self.body_2 = None
        self.dt = 0.1
        
        self.current_time = 0
        self.time_history = []
        self.body1_temp_history = []
        self.body2_temp_history = []
        
        self.timer = QTimer()
        self.timer.timeout.connect(self.timer_method)        
        
        self.setupUI()

    def setupUI(self):
        self.setWindowTitle("Heat Transfer")
        self.resize(620, 380)

        main_layout = QVBoxLayout(self)
        
        top_layout = QHBoxLayout()

        self.slider_1 = QSlider(Qt.Vertical)
        self.slider_1.setRange(0, 200)
        self.slider_1.setValue(200)
        self.slider_1.valueChanged.connect(self.left_temperature_changed)

        self.body_1_frame = QFrame()
        self.body_1_frame.setFixedSize(100, 140)        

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

        self.slider_2 = QSlider(Qt.Vertical)
        self.slider_2.setRange(0, 200)
        self.slider_2.setValue(0)
        self.slider_2.valueChanged.connect(self.right_temperature_changed)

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
        self.hcap_1_spin.valueChanged.connect(self.hcap_1_manual_changed)

        self.material_1_combo = QComboBox()
        self.material_1_combo.addItems(self.materials.keys())
        self.material_1_combo.currentTextChanged.connect(self.material_1_changed)
        
        left_grid.addWidget(QLabel("Temp."), 0, 0)
        left_grid.addWidget(self.temp_1_label, 0, 1)
        left_grid.addWidget(QLabel("Mass"), 1, 0)
        left_grid.addWidget(self.mass_1_spin, 1, 1)
        left_grid.addWidget(QLabel("H. Cap."), 2, 0)
        left_grid.addWidget(self.hcap_1_spin, 2, 1)
        left_grid.addWidget(QLabel("Material"), 3, 0)
        left_grid.addWidget(self.material_1_combo, 3, 1)
        

        center_buttons = QVBoxLayout()
        self.start_btn = QPushButton("Start")
        self.start_btn.setCheckable(True)
        self.start_btn.clicked.connect(self.start_stop_button_method)
        
        self.graphs_btn = QPushButton("Graphs")
        self.graphs_btn.clicked.connect(self.graph_window.show)

        self.about_btn = QPushButton("About")
        self.about_btn.clicked.connect(self.about_window.show)

        self.auto_stop_cb = QCheckBox("Auto-stop")
        self.auto_stop_cb.setChecked(True)

        center_buttons.addWidget(self.start_btn)
        center_buttons.addWidget(self.graphs_btn)
        center_buttons.addWidget(self.about_btn)
        center_buttons.addWidget(self.auto_stop_cb)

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
        self.hcap_2_spin.valueChanged.connect(self.hcap_2_manual_changed)

        self.material_2_combo = QComboBox()
        self.material_2_combo.addItems(self.materials.keys())
        self.material_2_combo.currentTextChanged.connect(self.material_2_changed)

        right_grid.addWidget(self.temp_2_label, 0, 0)
        right_grid.addWidget(QLabel("Temp."), 0, 1)
        right_grid.addWidget(self.mass_2_spin, 1, 0)
        right_grid.addWidget(QLabel("Mass"), 1, 1)
        right_grid.addWidget(self.hcap_2_spin, 2, 0)
        right_grid.addWidget(QLabel("H. Cap."), 2, 1)
        right_grid.addWidget(self.material_2_combo, 3, 0)
        right_grid.addWidget(QLabel("Material"), 3, 1)

        bottom_layout.addLayout(left_grid)
        bottom_layout.addSpacing(20)
        bottom_layout.addLayout(center_buttons)
        bottom_layout.addSpacing(20)
        bottom_layout.addLayout(right_grid)

        main_layout.addLayout(bottom_layout)

        self.left_temperature_changed()
        self.right_temperature_changed()

    def set_body_color(self, frame, temp):        
        red = int((temp / 200) * 255)
        red = max(0, min(255, red))
        frame.setStyleSheet(f"background-color: rgb({red}, 0, 0); border-radius: 6px;")
    
    def left_temperature_changed(self):
        temp = self.slider_1.value()
        self.temp_1_label.setText(f"{temp:.1f} °C")
        self.set_body_color(self.body_1_frame, temp)
    
    def right_temperature_changed(self):
        temp = self.slider_2.value()
        self.temp_2_label.setText(f"{temp:.1f} °C")
        self.set_body_color(self.body_2_frame, temp)

    def start_stop_button_method(self):
        if self.start_btn.isChecked():
            self.start_btn.setText("Stop")            
            self.body_1 = Body(
                self.mass_1_spin.value(),
                self.hcap_1_spin.value(),
                self.slider_1.value()
            )
            self.body_2 = Body(
                self.mass_2_spin.value(),
                self.hcap_2_spin.value(),
                self.slider_2.value()
            )
            self.timer.start(int(self.dt * 1000))
            
            self.current_time = 0
            self.time_history = [0]
            self.body1_temp_history = [self.body_1.temperature]
            self.body2_temp_history = [self.body_2.temperature]
        else:
            self.start_btn.setText("Start")
            self.timer.stop()

    def timer_method(self):                
        sigma = self.cond_spin.value()
        t1 = self.body_1.temperature
        t2 = self.body_2.temperature
        
        i1 = sigma * (t2 - t1)
        i2 = sigma * (t1 - t2)
        q1 = i1 * self.dt
        q2 = i2 * self.dt
        
        new_t1 = self.body_1.add_heat(q1)
        new_t2 = self.body_2.add_heat(q2)
                
        self.current_time += self.dt
        self.time_history.append(self.current_time)
        self.body1_temp_history.append(new_t1)
        self.body2_temp_history.append(new_t2)
        
        self.slider_1.setValue(int(round(new_t1)))
        self.slider_2.setValue(int(round(new_t2)))

        self.temp_1_label.setText(f"{new_t1:.1f} °C")
        self.temp_2_label.setText(f"{new_t2:.1f} °C")

        self.set_body_color(self.body_1_frame, new_t1)
        self.set_body_color(self.body_2_frame, new_t2)
        
        if self.auto_stop_cb.isChecked() and abs(new_t1 - new_t2) < 0.1:
            self.timer.stop()
            self.start_btn.setChecked(False)
            self.start_btn.setText("Start")
            
    def material_1_changed(self, material_name):
        hcap = self.materials[material_name]
        if hcap is not None:
            self.hcap_1_spin.blockSignals(True)
            self.hcap_1_spin.setValue(hcap)
            self.hcap_1_spin.blockSignals(False)

    def hcap_1_manual_changed(self):
        self.material_1_combo.blockSignals(True)
        self.material_1_combo.setCurrentText("Custom")
        self.material_1_combo.blockSignals(False)

    def material_2_changed(self, material_name):
        hcap = self.materials[material_name]
        if hcap is not None:
            self.hcap_2_spin.blockSignals(True)
            self.hcap_2_spin.setValue(hcap)
            self.hcap_2_spin.blockSignals(False)

    def hcap_2_manual_changed(self):
        self.material_2_combo.blockSignals(True)
        self.material_2_combo.setCurrentText("Custom")
        self.material_2_combo.blockSignals(False)
        
if __name__ == "__main__":
    app = QApplication(sys.argv)
    window = HeatTransfer()
    window.show()
    sys.exit(app.exec())