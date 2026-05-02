"""
Dialogs - Various dialog windows
"""

from PyQt5.QtWidgets import (
    QDialog, QDialogButtonBox, QFormLayout, QComboBox,
    QDoubleSpinBox, QLabel
)


class NewLabelDialog(QDialog):
    """Dialog for creating a new label"""
    def __init__(self, parent=None):
        super().__init__(parent)
        self.setWindowTitle("New Label")
        self.init_ui()
    
    def init_ui(self):
        layout = QFormLayout(self)
        
        # DPI selection
        self.dpi_combo = QComboBox()
        self.dpi_combo.addItems(['150 dpi (6 dot/mm)', '200 dpi (8 dot/mm)', 
                                  '300 dpi (12 dot/mm)', '600 dpi (24 dot/mm)'])
        self.dpi_combo.setCurrentIndex(1)  # 200 dpi default
        layout.addRow("Printer Resolution:", self.dpi_combo)
        
        # Width in inches
        self.width_spin = QDoubleSpinBox()
        self.width_spin.setRange(0.5, 20.0)
        self.width_spin.setValue(4.0)
        self.width_spin.setSuffix(' inches')
        layout.addRow("Label Width:", self.width_spin)
        
        # Height in inches
        self.height_spin = QDoubleSpinBox()
        self.height_spin.setRange(0.5, 20.0)
        self.height_spin.setValue(3.0)
        self.height_spin.setSuffix(' inches')
        layout.addRow("Label Height:", self.height_spin)
        
        # Dots display
        self.dots_label = QLabel()
        self.update_dots_label()
        layout.addRow("Size in dots:", self.dots_label)
        
        # Connect signals
        self.dpi_combo.currentIndexChanged.connect(self.update_dots_label)
        self.width_spin.valueChanged.connect(self.update_dots_label)
        self.height_spin.valueChanged.connect(self.update_dots_label)
        
        # Buttons
        buttons = QDialogButtonBox(QDialogButtonBox.Ok | QDialogButtonBox.Cancel)
        buttons.accepted.connect(self.accept)
        buttons.rejected.connect(self.reject)
        layout.addRow(buttons)
    
    def update_dots_label(self):
        """Update the dots label based on current selections"""
        dpi = self.get_dpi()
        width_dots = int(self.width_spin.value() * dpi)
        height_dots = int(self.height_spin.value() * dpi)
        self.dots_label.setText(f"{width_dots} x {height_dots} dots")
    
    def get_dpi(self) -> int:
        """Get selected DPI value"""
        dpi_map = {0: 150, 1: 200, 2: 300, 3: 600}
        return dpi_map[self.dpi_combo.currentIndex()]
    
    def get_label_size(self) -> tuple:
        """Get label size in dots"""
        dpi = self.get_dpi()
        width_dots = int(self.width_spin.value() * dpi)
        height_dots = int(self.height_spin.value() * dpi)
        return width_dots, height_dots, dpi