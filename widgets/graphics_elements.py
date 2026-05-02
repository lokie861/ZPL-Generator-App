"""
Graphics Elements - Visual representations of ZPL elements on canvas
"""

from PyQt5.QtWidgets import QGraphicsRectItem, QGraphicsItem
from PyQt5.QtCore import Qt, QRectF
from PyQt5.QtGui import QPen, QColor, QBrush, QFont


class GraphicsElement(QGraphicsRectItem):
    """Visual representation of ZPL element on canvas"""
    def __init__(self, zpl_element, parent=None):
        super().__init__(parent)
        self.zpl_element = zpl_element
        self.setFlag(QGraphicsItem.ItemIsMovable, True)
        self.setFlag(QGraphicsItem.ItemIsSelectable, True)
        self.setFlag(QGraphicsItem.ItemSendsGeometryChanges, True)
        self.update_visual()
    
    def update_visual(self):
        """Update visual representation based on ZPL element"""
        if self.zpl_element.element_type == 'text':
            width = self.zpl_element.properties.get('width', 30) * 3
            height = self.zpl_element.properties.get('height', 30)
            self.setRect(0, 0, width, height)
            self.setBrush(QColor(200, 200, 255, 100))
        elif self.zpl_element.element_type == 'barcode':
            height = self.zpl_element.properties.get('height', 100)
            self.setRect(0, 0, 200, height)
            self.setBrush(QColor(255, 200, 200, 100))
        elif self.zpl_element.element_type == 'box':
            width = self.zpl_element.properties.get('width', 200)
            height = self.zpl_element.properties.get('height', 100)
            thickness = self.zpl_element.properties.get('thickness', 2)
            self.setRect(0, 0, width, height)
            self.setBrush(Qt.NoBrush)
            self.setPen(QPen(Qt.black, thickness))
        elif self.zpl_element.element_type == 'line':
            width = self.zpl_element.properties.get('width', 200)
            height = self.zpl_element.properties.get('height', 0)
            thickness = self.zpl_element.properties.get('thickness', 2)
            self.setRect(0, 0, width, max(height, thickness))
            self.setBrush(Qt.black)
        elif self.zpl_element.element_type == 'image':
            self.setRect(0, 0, 100, 100)
            self.setBrush(QColor(200, 255, 200, 100))
        
        self.setPos(self.zpl_element.x, self.zpl_element.y)
    
    def itemChange(self, change, value):
        if change == QGraphicsItem.ItemPositionChange and self.scene():
            new_pos = value
            self.zpl_element.x = int(new_pos.x())
            self.zpl_element.y = int(new_pos.y())
        return super().itemChange(change, value)
    
    def paint(self, painter, option, widget=None):
        super().paint(painter, option, widget)
        
        # Draw text label for text elements
        if self.zpl_element.element_type == 'text':
            painter.setPen(Qt.black)
            font = QFont("Arial", 10)
            painter.setFont(font)
            text = self.zpl_element.properties.get('text', 'Text')
            painter.drawText(self.rect(), Qt.AlignCenter, text)
        
        # Draw barcode representation
        elif self.zpl_element.element_type == 'barcode':
            painter.setPen(Qt.black)
            rect = self.rect()
            # Draw simple barcode bars - FIXED: Convert to int
            bar_width = 3
            x_pos = 0
            while x_pos < int(rect.width()):
                # Convert all values to int to fix fillRect error
                painter.fillRect(
                    int(x_pos), 
                    0, 
                    bar_width, 
                    int(rect.height() - 20),  # Convert to int
                    Qt.black
                )
                x_pos += bar_width * 2
            
            # Draw data below
            font = QFont("Arial", 8)
            painter.setFont(font)
            data = self.zpl_element.properties.get('data', '123456')
            painter.drawText(rect, Qt.AlignBottom | Qt.AlignHCenter, data)