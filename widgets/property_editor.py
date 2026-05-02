"""
Property Editor - Edit properties of selected ZPL elements
"""

from typing import Optional
from PyQt5.QtWidgets import (
    QWidget, QVBoxLayout, QScrollArea, QFormLayout,
    QLabel, QSpinBox, QLineEdit, QComboBox, QCheckBox
)
from PyQt5.QtCore import Qt, pyqtSignal
from models.zpl_elements import ZPLElement


class PropertyEditor(QWidget):
    """Property editor for selected ZPL elements"""
    propertyChanged = pyqtSignal()
    
    def __init__(self, parent=None):
        super().__init__(parent)
        self.current_element: Optional[ZPLElement] = None
        self.init_ui()
    
    def init_ui(self):
        layout = QVBoxLayout(self)
        
        # Title
        title = QLabel("Properties")
        title.setStyleSheet("font-weight: bold; font-size: 14px;")
        layout.addWidget(title)
        
        # Scroll area for properties
        scroll = QScrollArea()
        scroll.setWidgetResizable(True)
        scroll.setHorizontalScrollBarPolicy(Qt.ScrollBarAlwaysOff)
        
        self.property_widget = QWidget()
        self.property_layout = QFormLayout(self.property_widget)
        scroll.setWidget(self.property_widget)
        
        layout.addWidget(scroll)
        
        # No selection label
        self.no_selection_label = QLabel("No element selected")
        self.no_selection_label.setAlignment(Qt.AlignCenter)
        layout.addWidget(self.no_selection_label)
        
    def set_element(self, element: ZPLElement):
        """Set the element to edit"""
        self.current_element = element
        self.refresh_properties()
        self.no_selection_label.hide()
    
    def clear(self):
        """Clear the property editor"""
        self.current_element = None
        # Clear all widgets from layout
        while self.property_layout.count():
            item = self.property_layout.takeAt(0)
            if item.widget():
                item.widget().deleteLater()
        self.no_selection_label.show()
    
    def refresh_properties(self):
        """Refresh property widgets based on element type"""
        # Clear existing widgets
        while self.property_layout.count():
            item = self.property_layout.takeAt(0)
            if item.widget():
                item.widget().deleteLater()
        
        if not self.current_element:
            return
        
        # Common properties
        self.add_position_properties()
        self.add_rotation_property()
        
        # Type-specific properties
        if self.current_element.element_type == 'text':
            self.add_text_properties()
        elif self.current_element.element_type == 'barcode':
            self.add_barcode_properties()
        elif self.current_element.element_type == 'box':
            self.add_box_properties()
        elif self.current_element.element_type == 'line':
            self.add_line_properties()
        elif self.current_element.element_type == 'image':
            self.add_image_properties()
    
    def add_position_properties(self):
        """Add position properties"""
        # X position
        x_spin = QSpinBox()
        x_spin.setRange(0, 10000)
        x_spin.setValue(self.current_element.x)
        x_spin.valueChanged.connect(lambda v: self.update_property('x', v))
        self.property_layout.addRow("X Position:", x_spin)
        
        # Y position
        y_spin = QSpinBox()
        y_spin.setRange(0, 10000)
        y_spin.setValue(self.current_element.y)
        y_spin.valueChanged.connect(lambda v: self.update_property('y', v))
        self.property_layout.addRow("Y Position:", y_spin)
    
    def add_rotation_property(self):
        """Add rotation property"""
        rotation_combo = QComboBox()
        rotation_combo.addItems(['N - Normal', 'R - Rotated 90°', 'I - Inverted 180°', 'B - Bottom-up 270°'])
        rotations = {'N': 0, 'R': 1, 'I': 2, 'B': 3}
        rotation_combo.setCurrentIndex(rotations.get(self.current_element.rotation, 0))
        rotation_combo.currentIndexChanged.connect(
            lambda idx: self.update_property('rotation', ['N', 'R', 'I', 'B'][idx])
        )
        self.property_layout.addRow("Rotation:", rotation_combo)
    
    def add_text_properties(self):
        """Add text-specific properties"""
        # Text content
        text_edit = QLineEdit()
        text_edit.setText(self.current_element.properties.get('text', 'Text'))
        text_edit.textChanged.connect(lambda t: self.update_element_property('text', t))
        self.property_layout.addRow("Text:", text_edit)
        
        # Font
        font_combo = QComboBox()
        fonts = ['A', 'B', 'D', 'E', 'F', 'G', 'H', '0']
        font_combo.addItems(fonts)
        font_combo.setCurrentText(self.current_element.properties.get('font', 'A'))
        font_combo.currentTextChanged.connect(lambda f: self.update_element_property('font', f))
        self.property_layout.addRow("Font:", font_combo)
        
        # Height
        height_spin = QSpinBox()
        height_spin.setRange(10, 1000)
        height_spin.setValue(self.current_element.properties.get('height', 30))
        height_spin.valueChanged.connect(lambda v: self.update_element_property('height', v))
        self.property_layout.addRow("Height (dots):", height_spin)
        
        # Width
        width_spin = QSpinBox()
        width_spin.setRange(10, 1000)
        width_spin.setValue(self.current_element.properties.get('width', 30))
        width_spin.valueChanged.connect(lambda v: self.update_element_property('width', v))
        self.property_layout.addRow("Width (dots):", width_spin)
    
    def add_barcode_properties(self):
        """Add barcode-specific properties"""
        # Barcode data
        data_edit = QLineEdit()
        data_edit.setText(self.current_element.properties.get('data', '123456'))
        data_edit.textChanged.connect(lambda t: self.update_element_property('data', t))
        self.property_layout.addRow("Data:", data_edit)
        
        # Barcode type
        type_combo = QComboBox()
        barcode_types = [
            ('3', 'Code 39'),
            ('C', 'Code 128'),
            ('2', 'Interleaved 2 of 5'),
            ('E', 'EAN-13'),
            ('U', 'UPC-A'),
            ('Q', 'QR Code'),
            ('X', 'Data Matrix')
        ]
        for code, name in barcode_types:
            type_combo.addItem(name, code)
        
        current_type = self.current_element.properties.get('barcode_type', '3')
        index = type_combo.findData(current_type)
        if index >= 0:
            type_combo.setCurrentIndex(index)
        
        type_combo.currentIndexChanged.connect(
            lambda idx: self.update_element_property('barcode_type', type_combo.itemData(idx))
        )
        self.property_layout.addRow("Type:", type_combo)
        
        # Height
        height_spin = QSpinBox()
        height_spin.setRange(10, 1000)
        height_spin.setValue(self.current_element.properties.get('height', 100))
        height_spin.valueChanged.connect(lambda v: self.update_element_property('height', v))
        self.property_layout.addRow("Height (dots):", height_spin)
        
        # Interpretation line
        interp_check = QCheckBox("Show interpretation line")
        interp_check.setChecked(self.current_element.properties.get('interpretation_line', 'Y') == 'Y')
        interp_check.stateChanged.connect(
            lambda s: self.update_element_property('interpretation_line', 'Y' if s else 'N')
        )
        self.property_layout.addRow("", interp_check)
    
    def add_box_properties(self):
        """Add box-specific properties"""
        # Width
        width_spin = QSpinBox()
        width_spin.setRange(1, 10000)
        width_spin.setValue(self.current_element.properties.get('width', 200))
        width_spin.valueChanged.connect(lambda v: self.update_element_property('width', v))
        self.property_layout.addRow("Width (dots):", width_spin)
        
        # Height
        height_spin = QSpinBox()
        height_spin.setRange(1, 10000)
        height_spin.setValue(self.current_element.properties.get('height', 100))
        height_spin.valueChanged.connect(lambda v: self.update_element_property('height', v))
        self.property_layout.addRow("Height (dots):", height_spin)
        
        # Thickness
        thickness_spin = QSpinBox()
        thickness_spin.setRange(1, 100)
        thickness_spin.setValue(self.current_element.properties.get('thickness', 2))
        thickness_spin.valueChanged.connect(lambda v: self.update_element_property('thickness', v))
        self.property_layout.addRow("Thickness:", thickness_spin)
        
        # Corner radius
        corner_spin = QSpinBox()
        corner_spin.setRange(0, 100)
        corner_spin.setValue(self.current_element.properties.get('corner_radius', 0))
        corner_spin.valueChanged.connect(lambda v: self.update_element_property('corner_radius', v))
        self.property_layout.addRow("Corner Radius:", corner_spin)
    
    def add_line_properties(self):
        """Add line-specific properties"""
        # Width
        width_spin = QSpinBox()
        width_spin.setRange(0, 10000)
        width_spin.setValue(self.current_element.properties.get('width', 200))
        width_spin.valueChanged.connect(lambda v: self.update_element_property('width', v))
        self.property_layout.addRow("Width (dots):", width_spin)
        
        # Height (0 for horizontal line)
        height_spin = QSpinBox()
        height_spin.setRange(0, 10000)
        height_spin.setValue(self.current_element.properties.get('height', 0))
        height_spin.valueChanged.connect(lambda v: self.update_element_property('height', v))
        self.property_layout.addRow("Height (dots):", height_spin)
        
        # Thickness
        thickness_spin = QSpinBox()
        thickness_spin.setRange(1, 100)
        thickness_spin.setValue(self.current_element.properties.get('thickness', 2))
        thickness_spin.valueChanged.connect(lambda v: self.update_element_property('thickness', v))
        self.property_layout.addRow("Thickness:", thickness_spin)
    
    def add_image_properties(self):
        """Add image-specific properties"""
        # Image name
        name_edit = QLineEdit()
        name_edit.setText(self.current_element.properties.get('image_name', 'IMAGE.GRF'))
        name_edit.textChanged.connect(lambda t: self.update_element_property('image_name', t))
        self.property_layout.addRow("Image Name:", name_edit)
        
        # Magnification X
        mag_x_spin = QSpinBox()
        mag_x_spin.setRange(1, 10)
        mag_x_spin.setValue(self.current_element.properties.get('magnification_x', 1))
        mag_x_spin.valueChanged.connect(lambda v: self.update_element_property('magnification_x', v))
        self.property_layout.addRow("Magnification X:", mag_x_spin)
        
        # Magnification Y
        mag_y_spin = QSpinBox()
        mag_y_spin.setRange(1, 10)
        mag_y_spin.setValue(self.current_element.properties.get('magnification_y', 1))
        mag_y_spin.valueChanged.connect(lambda v: self.update_element_property('magnification_y', v))
        self.property_layout.addRow("Magnification Y:", mag_y_spin)
    
    def update_property(self, key: str, value):
        """Update element property"""
        if self.current_element:
            setattr(self.current_element, key, value)
            self.propertyChanged.emit()
    
    def update_element_property(self, key: str, value):
        """Update element's properties dictionary"""
        if self.current_element:
            self.current_element.properties[key] = value
            self.propertyChanged.emit()