"""
ZPL Preview Widget - Preview ZPL code and output
"""

from PyQt5.QtWidgets import QWidget, QVBoxLayout, QTabWidget, QTextEdit, QPushButton, QLabel, QApplication
from PyQt5.QtCore import Qt
from PyQt5.QtGui import QFont


class ZPLPreviewWidget(QWidget):
    """Widget to preview ZPL code and simulated output"""
    def __init__(self, parent=None):
        super().__init__(parent)
        self.init_ui()
    
    def init_ui(self):
        layout = QVBoxLayout(self)
        
        # Tab widget for code and preview
        self.tabs = QTabWidget()
        
        # ZPL Code tab
        self.code_text = QTextEdit()
        self.code_text.setFont(QFont("Courier", 10))
        self.code_text.setReadOnly(True)
        self.tabs.addTab(self.code_text, "ZPL Code")
        
        # Preview tab (simplified)
        preview_widget = QWidget()
        preview_layout = QVBoxLayout(preview_widget)
        preview_label = QLabel("Preview: Use canvas to see visual representation")
        preview_label.setAlignment(Qt.AlignCenter)
        preview_label.setStyleSheet("color: gray; font-style: italic;")
        preview_layout.addWidget(preview_label)
        self.tabs.addTab(preview_widget, "Preview")
        
        layout.addWidget(self.tabs)
        
        # Copy button
        self.copy_button = QPushButton("Copy ZPL Code")
        self.copy_button.clicked.connect(self.copy_code)
        layout.addWidget(self.copy_button)
    
    def set_zpl_code(self, code: str):
        """Set ZPL code to display"""
        self.code_text.setPlainText(code)
    
    def copy_code(self):
        """Copy ZPL code to clipboard"""
        QApplication.clipboard().setText(self.code_text.toPlainText())