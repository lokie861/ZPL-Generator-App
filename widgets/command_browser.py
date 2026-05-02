"""
ZPL Command Browser - Browse and search ZPL commands
"""

from PyQt5.QtWidgets import (
    QWidget, QVBoxLayout, QLabel, QLineEdit, QTreeWidget,
    QTreeWidgetItem, QGroupBox, QTextEdit, QPushButton, QTreeWidgetItemIterator
)
from PyQt5.QtCore import Qt, pyqtSignal
from PyQt5.QtGui import QFont


class ZPLCommandBrowser(QWidget):
    """Browser for ZPL commands"""
    commandSelected = pyqtSignal(str, dict)
    
    def __init__(self, parent=None):
        super().__init__(parent)
        self.init_ui()
        self.load_commands()
    
    def init_ui(self):
        layout = QVBoxLayout(self)
        
        # Title
        title = QLabel("ZPL Commands")
        title.setStyleSheet("font-weight: bold; font-size: 14px;")
        layout.addWidget(title)
        
        # Search box
        self.search_box = QLineEdit()
        self.search_box.setPlaceholderText("Search commands...")
        self.search_box.textChanged.connect(self.filter_commands)
        layout.addWidget(self.search_box)
        
        # Command tree
        self.command_tree = QTreeWidget()
        self.command_tree.setHeaderLabels(["Command", "Description"])
        self.command_tree.setColumnWidth(0, 150)
        self.command_tree.itemDoubleClicked.connect(self.on_command_double_clicked)
        layout.addWidget(self.command_tree)
        
        # Command details
        details_group = QGroupBox("Command Details")
        details_layout = QVBoxLayout()
        self.details_text = QTextEdit()
        self.details_text.setReadOnly(True)
        self.details_text.setMaximumHeight(200)
        details_layout.addWidget(self.details_text)
        details_group.setLayout(details_layout)
        layout.addWidget(details_group)
        
        # Add to canvas button
        self.add_button = QPushButton("Add to Canvas")
        self.add_button.clicked.connect(self.on_add_clicked)
        layout.addWidget(self.add_button)
    
    def load_commands(self):
        """Load ZPL commands organized by category"""
        commands = {
            "Text & Fonts": [
                ("^A", "Scalable/Bitmapped Font", "Specify font to use in text field"),
                ("^A@", "Use Font Name", "Use font name instead of character designation"),
                ("^CF", "Change Default Font", "Change alphanumeric default font"),
                ("^CI", "Change International Font", "Change international font encoding"),
                ("^FD", "Field Data", "Define field data"),
                ("^FO", "Field Origin", "Set field origin position"),
                ("^FS", "Field Separator", "Denote end of field definition"),
            ],
            "Barcodes": [
                ("^B0", "Aztec Bar Code", "Aztec 2D barcode"),
                ("^B1", "Code 11", "Code 11 barcode"),
                ("^B2", "Interleaved 2 of 5", "Interleaved 2 of 5 barcode"),
                ("^B3", "Code 39", "Code 39 barcode"),
                ("^B7", "PDF417", "PDF417 2D barcode"),
                ("^B8", "EAN-8", "EAN-8 barcode"),
                ("^B9", "UPC-E", "UPC-E barcode"),
                ("^BC", "Code 128", "Code 128 barcode (Subsets A, B, C)"),
                ("^BE", "EAN-13", "EAN-13 barcode"),
                ("^BQ", "QR Code", "QR Code 2D barcode"),
                ("^BU", "UPC-A", "UPC-A barcode"),
                ("^BX", "Data Matrix", "Data Matrix 2D barcode"),
                ("^BY", "Bar Code Field Default", "Set default values for barcode"),
            ],
            "Graphics": [
                ("^GB", "Graphic Box", "Draw a box"),
                ("^GC", "Graphic Circle", "Draw a circle"),
                ("^GD", "Graphic Diagonal Line", "Draw diagonal line"),
                ("^GE", "Graphic Ellipse", "Draw an ellipse"),
                ("^GF", "Graphic Field", "Download graphic field"),
                ("^XG", "Recall Graphic", "Recall stored graphic"),
            ],
            "Label Format": [
                ("^XA", "Start Format", "Start of label format"),
                ("^XZ", "End Format", "End of label format"),
                ("^LL", "Label Length", "Define label length"),
                ("^LH", "Label Home", "Set label home position"),
                ("^LS", "Label Shift", "Shift label position"),
                ("^LT", "Label Top", "Set label top position"),
                ("^PW", "Print Width", "Set print width"),
                ("^PO", "Print Orientation", "Set print orientation"),
            ],
            "Print Control": [
                ("^PQ", "Print Quantity", "Set print quantity"),
                ("^PR", "Print Rate", "Set print speed"),
                ("^MD", "Media Darkness", "Set print darkness"),
                ("^MM", "Print Mode", "Set print mode (tear-off, peel-off, etc)"),
                ("^MN", "Media Tracking", "Set media tracking"),
            ],
        }
        
        for category, items in commands.items():
            category_item = QTreeWidgetItem([category])
            category_item.setFont(0, QFont("Arial", 10, QFont.Bold))
            self.command_tree.addTopLevelItem(category_item)
            
            for cmd, name, desc in items:
                item = QTreeWidgetItem([f"{cmd} - {name}", desc])
                item.setData(0, Qt.UserRole, {'command': cmd, 'name': name, 'description': desc})
                category_item.addChild(item)
        
        self.command_tree.expandAll()
    
    def filter_commands(self, text: str):
        """Filter commands based on search text"""
        text = text.lower()
        iterator = QTreeWidgetItemIterator(self.command_tree)
        
        while iterator.value():
            item = iterator.value()
            if item.parent():  # Only filter child items
                item_text = item.text(0).lower() + item.text(1).lower()
                item.setHidden(text not in item_text if text else False)
            iterator += 1
    
    def on_command_double_clicked(self, item: QTreeWidgetItem, column: int):
        """Handle command double-click"""
        data = item.data(0, Qt.UserRole)
        if data:
            self.show_command_details(data)
    
    def show_command_details(self, data: dict):
        """Show detailed command information"""
        details = f"<h3>{data['command']} - {data['name']}</h3>"
        details += f"<p><b>Description:</b> {data['description']}</p>"
        details += "<p><b>Format:</b> " + self.get_command_format(data['command']) + "</p>"
        self.details_text.setHtml(details)
    
    def get_command_format(self, command: str) -> str:
        """Get command format string"""
        formats = {
            "^A": "^Afo,h,w",
            "^FO": "^FOx,y,z",
            "^FD": "^FDdata^FS",
            "^GB": "^GBw,h,t,c,r",
            "^B3": "^B3o,e,h,f,g",
            "^BC": "^BCo,h,f,g,e,m",
            "^BQ": "^BQa,b,c,d,e",
            "^XA": "^XA",
            "^XZ": "^XZ",
        }
        return formats.get(command, command)
    
    def on_add_clicked(self):
        """Handle add to canvas button"""
        current = self.command_tree.currentItem()
        if current:
            data = current.data(0, Qt.UserRole)
            if data:
                self.commandSelected.emit(data['command'], data)