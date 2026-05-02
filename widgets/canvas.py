"""
Label Canvas - Main canvas for designing ZPL labels
"""

from typing import List
from PyQt5.QtWidgets import QGraphicsView, QGraphicsScene
from PyQt5.QtCore import Qt, pyqtSignal
from PyQt5.QtGui import QPainter, QBrush, QColor, QPen
from widgets.graphics_elements import GraphicsElement
from models.zpl_elements import ZPLElement


class LabelCanvas(QGraphicsView):
    """Canvas for designing ZPL labels"""
    elementSelected = pyqtSignal(ZPLElement)
    
    def __init__(self, parent=None):
        super().__init__(parent)
        self.scene = QGraphicsScene(self)
        self.setScene(self.scene)
        self.setRenderHint(QPainter.Antialiasing)
        self.setDragMode(QGraphicsView.RubberBandDrag)
        
        # Label properties (dots)
        self.label_width = 800  # 4 inches at 200 dpi
        self.label_height = 600  # 3 inches at 200 dpi
        self.dpi = 200  # dots per inch
        
        # Set scene size
        self.scene.setSceneRect(0, 0, self.label_width, self.label_height)
        
        # Draw label boundary
        self.boundary = self.scene.addRect(
            0, 0, self.label_width, self.label_height,
            QPen(Qt.darkGray, 2, Qt.DashLine)
        )
        self.boundary.setZValue(-1)
        
        # Store graphics elements
        self.graphics_elements: List[GraphicsElement] = []
        
        # Connect selection
        self.scene.selectionChanged.connect(self.on_selection_changed)
        
        # Set background
        self.setBackgroundBrush(QBrush(QColor(240, 240, 240)))
    
    def set_label_size(self, width: int, height: int):
        """Set label dimensions in dots"""
        self.label_width = width
        self.label_height = height
        self.scene.setSceneRect(0, 0, width, height)
        self.boundary.setRect(0, 0, width, height)
    
    def add_element(self, zpl_element: ZPLElement):
        """Add a ZPL element to the canvas"""
        graphics_element = GraphicsElement(zpl_element)
        self.scene.addItem(graphics_element)
        self.graphics_elements.append(graphics_element)
        return graphics_element
    
    def remove_selected(self):
        """Remove selected elements"""
        selected_items = self.scene.selectedItems()
        for item in selected_items:
            if isinstance(item, GraphicsElement):
                self.graphics_elements.remove(item)
                self.scene.removeItem(item)
    
    def clear_canvas(self):
        """Clear all elements from canvas"""
        for elem in self.graphics_elements[:]:
            self.scene.removeItem(elem)
        self.graphics_elements.clear()
    
    def get_all_elements(self) -> List[ZPLElement]:
        """Get all ZPL elements"""
        return [ge.zpl_element for ge in self.graphics_elements]
    
    def on_selection_changed(self):
        """Handle selection changes"""
        selected_items = self.scene.selectedItems()
        if selected_items and isinstance(selected_items[0], GraphicsElement):
            self.elementSelected.emit(selected_items[0].zpl_element)
    
    def wheelEvent(self, event):
        """Handle zoom with mouse wheel"""
        factor = 1.2
        if event.angleDelta().y() > 0:
            self.scale(factor, factor)
        else:
            self.scale(1 / factor, 1 / factor)