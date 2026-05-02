"""
Main Window - ZPL Designer Main Application Window
"""

import os
import json
from typing import Optional, List
from PyQt5.QtWidgets import (
    QMainWindow, QToolBar, QAction, QFileDialog, QMessageBox,
    QDockWidget, QMenu
)
from PyQt5.QtCore import Qt, QSettings
from PyQt5.QtGui import QKeySequence

from models.zpl_elements import (
    ZPLElement, ZPLTextElement, ZPLBarcodeElement,
    ZPLBoxElement, ZPLLineElement, ZPLImageElement
)
from widgets import (
    LabelCanvas, PropertyEditor, ZPLCommandBrowser, ZPLPreviewWidget
)
from ui.dialogs import NewLabelDialog


class ZPLDesignerMainWindow(QMainWindow):
    """Main application window"""
    def __init__(self):
        super().__init__()
        self.current_file: Optional[str] = None
        self.modified = False
        self.settings = QSettings('ZPLDesigner', 'Settings')
        self.recent_files: List[str] = self.settings.value('recent_files', []) or []
        
        self.init_ui()
        self.create_actions()
        self.create_menus()
        self.create_toolbars()
        self.create_dock_widgets()
        
        # Set window properties
        self.setWindowTitle("ZPL Label Designer")
        self.resize(1400, 900)
        
        # Show new label dialog on startup
        self.new_label()
    
    def init_ui(self):
        """Initialize the user interface"""
        # Central widget - main canvas
        self.canvas = LabelCanvas()
        self.canvas.elementSelected.connect(self.on_element_selected)
        self.setCentralWidget(self.canvas)
        
        # Status bar
        self.statusBar().showMessage("Ready")
    
    def create_actions(self):
        """Create menu and toolbar actions"""
        # File actions
        self.new_action = QAction("New", self)
        self.new_action.setShortcut(QKeySequence.New)
        self.new_action.triggered.connect(self.new_label)
        
        self.open_action = QAction("Open...", self)
        self.open_action.setShortcut(QKeySequence.Open)
        self.open_action.triggered.connect(self.open_file)
        
        self.save_action = QAction("Save", self)
        self.save_action.setShortcut(QKeySequence.Save)
        self.save_action.triggered.connect(self.save_file)
        
        self.save_as_action = QAction("Save As...", self)
        self.save_as_action.setShortcut(QKeySequence.SaveAs)
        self.save_as_action.triggered.connect(self.save_file_as)
        
        self.export_zpl_action = QAction("Export ZPL...", self)
        self.export_zpl_action.triggered.connect(self.export_zpl)
        
        self.export_prn_action = QAction("Export PRN Template...", self)
        self.export_prn_action.triggered.connect(self.export_prn)
        
        self.exit_action = QAction("Exit", self)
        self.exit_action.setShortcut(QKeySequence.Quit)
        self.exit_action.triggered.connect(self.close)
        
        # Edit actions
        self.delete_action = QAction("Delete", self)
        self.delete_action.setShortcut(QKeySequence.Delete)
        self.delete_action.triggered.connect(self.canvas.remove_selected)
        
        # Insert actions
        self.insert_text_action = QAction("Text Field", self)
        self.insert_text_action.triggered.connect(lambda: self.insert_element('text'))
        
        self.insert_barcode_action = QAction("Barcode", self)
        self.insert_barcode_action.triggered.connect(lambda: self.insert_element('barcode'))
        
        self.insert_box_action = QAction("Box", self)
        self.insert_box_action.triggered.connect(lambda: self.insert_element('box'))
        
        self.insert_line_action = QAction("Line", self)
        self.insert_line_action.triggered.connect(lambda: self.insert_element('line'))
        
        self.insert_image_action = QAction("Image", self)
        self.insert_image_action.triggered.connect(lambda: self.insert_element('image'))
        
        # View actions
        self.show_commands_action = QAction("ZPL Commands", self)
        self.show_commands_action.setCheckable(True)
        self.show_commands_action.setChecked(True)
        
        self.show_properties_action = QAction("Properties", self)
        self.show_properties_action.setCheckable(True)
        self.show_properties_action.setChecked(True)
        
        self.show_preview_action = QAction("Preview", self)
        self.show_preview_action.setCheckable(True)
        self.show_preview_action.setChecked(True)
        
        # Help actions
        self.about_action = QAction("About", self)
        self.about_action.triggered.connect(self.show_about)
        
        self.manual_action = QAction("ZPL II Manual", self)
        self.manual_action.triggered.connect(self.show_manual)
    
    def create_menus(self):
        """Create application menus"""
        # File menu
        file_menu = self.menuBar().addMenu("File")
        file_menu.addAction(self.new_action)
        file_menu.addAction(self.open_action)
        file_menu.addSeparator()
        file_menu.addAction(self.save_action)
        file_menu.addAction(self.save_as_action)
        file_menu.addSeparator()
        file_menu.addAction(self.export_zpl_action)
        file_menu.addAction(self.export_prn_action)
        file_menu.addSeparator()
        
        # Recent files menu
        self.recent_menu = file_menu.addMenu("Recent Files")
        self.update_recent_files_menu()
        
        file_menu.addSeparator()
        file_menu.addAction(self.exit_action)
        
        # Edit menu
        edit_menu = self.menuBar().addMenu("Edit")
        edit_menu.addAction(self.delete_action)
        
        # Insert menu
        insert_menu = self.menuBar().addMenu("Insert")
        insert_menu.addAction(self.insert_text_action)
        insert_menu.addAction(self.insert_barcode_action)
        insert_menu.addAction(self.insert_box_action)
        insert_menu.addAction(self.insert_line_action)
        insert_menu.addAction(self.insert_image_action)
        
        # View menu
        view_menu = self.menuBar().addMenu("View")
        view_menu.addAction(self.show_commands_action)
        view_menu.addAction(self.show_properties_action)
        view_menu.addAction(self.show_preview_action)
        
        # Help menu
        help_menu = self.menuBar().addMenu("Help")
        help_menu.addAction(self.manual_action)
        help_menu.addAction(self.about_action)
    
    def create_toolbars(self):
        """Create application toolbars"""
        # Main toolbar
        main_toolbar = self.addToolBar("Main")
        main_toolbar.setToolButtonStyle(Qt.ToolButtonTextUnderIcon)
        
        main_toolbar.addAction(self.new_action)
        main_toolbar.addAction(self.open_action)
        main_toolbar.addAction(self.save_action)
        main_toolbar.addSeparator()
        main_toolbar.addAction(self.insert_text_action)
        main_toolbar.addAction(self.insert_barcode_action)
        main_toolbar.addAction(self.insert_box_action)
        main_toolbar.addAction(self.insert_line_action)
        main_toolbar.addSeparator()
        main_toolbar.addAction(self.delete_action)
    
    def create_dock_widgets(self):
        """Create dock widgets"""
        # Command browser dock
        self.command_dock = QDockWidget("ZPL Commands", self)
        self.command_browser = ZPLCommandBrowser()
        self.command_browser.commandSelected.connect(self.on_command_selected)
        self.command_dock.setWidget(self.command_browser)
        self.addDockWidget(Qt.LeftDockWidgetArea, self.command_dock)
        self.show_commands_action.toggled.connect(self.command_dock.setVisible)
        
        # Property editor dock
        self.property_dock = QDockWidget("Properties", self)
        self.property_editor = PropertyEditor()
        self.property_editor.propertyChanged.connect(self.on_property_changed)
        self.property_dock.setWidget(self.property_editor)
        self.addDockWidget(Qt.RightDockWidgetArea, self.property_dock)
        self.show_properties_action.toggled.connect(self.property_dock.setVisible)
        
        # Preview dock
        self.preview_dock = QDockWidget("Preview", self)
        self.preview_widget = ZPLPreviewWidget()
        self.preview_dock.setWidget(self.preview_widget)
        self.addDockWidget(Qt.BottomDockWidgetArea, self.preview_dock)
        self.show_preview_action.toggled.connect(self.preview_dock.setVisible)
        
        # Update preview initially
        self.update_preview()
    
    def new_label(self):
        """Create a new label"""
        if self.check_save_changes():
            dialog = NewLabelDialog(self)
            if dialog.exec_():
                width, height, dpi = dialog.get_label_size()
                self.canvas.set_label_size(width, height)
                self.canvas.dpi = dpi
                self.canvas.clear_canvas()
                self.current_file = None
                self.modified = False
                self.update_window_title()
                self.statusBar().showMessage(f"New label created: {width}x{height} dots @ {dpi} dpi")
    
    def open_file(self):
        """Open a label design file"""
        if self.check_save_changes():
            filename, _ = QFileDialog.getOpenFileName(
                self, "Open Label Design", "",
                "ZPL Design Files (*.zpld);;All Files (*)"
            )
            if filename:
                self.load_file(filename)
    
    def load_file(self, filename: str):
        """Load a label design from file"""
        try:
            with open(filename, 'r') as f:
                data = json.load(f)
            
            # Set label properties
            self.canvas.set_label_size(data['label_width'], data['label_height'])
            self.canvas.dpi = data.get('dpi', 200)
            
            # Clear existing elements
            self.canvas.clear_canvas()
            
            # Load elements
            for elem_data in data['elements']:
                element = ZPLElement.from_dict(elem_data)
                self.canvas.add_element(element)
            
            self.current_file = filename
            self.modified = False
            self.add_recent_file(filename)
            self.update_window_title()
            self.update_preview()
            self.statusBar().showMessage(f"Loaded: {filename}")
            
        except Exception as e:
            QMessageBox.critical(self, "Error", f"Failed to load file:\n{str(e)}")
    
    def save_file(self):
        """Save the current label design"""
        if self.current_file:
            self.save_to_file(self.current_file)
        else:
            self.save_file_as()
    
    def save_file_as(self):
        """Save the label design with a new filename"""
        filename, _ = QFileDialog.getSaveFileName(
            self, "Save Label Design", "",
            "ZPL Design Files (*.zpld);;All Files (*)"
        )
        if filename:
            if not filename.endswith('.zpld'):
                filename += '.zpld'
            self.save_to_file(filename)
    
    def save_to_file(self, filename: str):
        """Save label design to file"""
        try:
            data = {
                'version': '1.0',
                'label_width': self.canvas.label_width,
                'label_height': self.canvas.label_height,
                'dpi': self.canvas.dpi,
                'elements': [elem.to_dict() for elem in self.canvas.get_all_elements()]
            }
            
            with open(filename, 'w') as f:
                json.dump(data, f, indent=2)
            
            self.current_file = filename
            self.modified = False
            self.add_recent_file(filename)
            self.update_window_title()
            self.statusBar().showMessage(f"Saved: {filename}")
            
        except Exception as e:
            QMessageBox.critical(self, "Error", f"Failed to save file:\n{str(e)}")
    
    def export_zpl(self):
        """Export ZPL code to file"""
        filename, _ = QFileDialog.getSaveFileName(
            self, "Export ZPL Code", "",
            "ZPL Files (*.zpl);;Text Files (*.txt);;All Files (*)"
        )
        if filename:
            try:
                zpl_code = self.generate_zpl_code()
                with open(filename, 'w') as f:
                    f.write(zpl_code)
                self.statusBar().showMessage(f"Exported ZPL: {filename}")
            except Exception as e:
                QMessageBox.critical(self, "Error", f"Failed to export ZPL:\n{str(e)}")
    
    def export_prn(self):
        """Export PRN template file"""
        filename, _ = QFileDialog.getSaveFileName(
            self, "Export PRN Template", "",
            "PRN Files (*.prn);;All Files (*)"
        )
        if filename:
            try:
                zpl_code = self.generate_zpl_code()
                with open(filename, 'w') as f:
                    f.write(zpl_code)
                self.statusBar().showMessage(f"Exported PRN template: {filename}")
            except Exception as e:
                QMessageBox.critical(self, "Error", f"Failed to export PRN:\n{str(e)}")
    
    def generate_zpl_code(self) -> str:
        """Generate ZPL code from current design"""
        zpl = "^XA\n"  # Start format
        
        # Add label width and length
        zpl += f"^PW{self.canvas.label_width}\n"
        zpl += f"^LL{self.canvas.label_height}\n"
        
        # Add all elements
        for element in self.canvas.get_all_elements():
            zpl += element.to_zpl()
        
        zpl += "^XZ\n"  # End format
        
        return zpl
    
    def insert_element(self, element_type: str):
        """Insert a new element onto the canvas"""
        # Create element at center of visible area
        center_x = self.canvas.label_width // 4
        center_y = self.canvas.label_height // 4
        
        if element_type == 'text':
            element = ZPLTextElement(center_x, center_y, "Sample Text")
        elif element_type == 'barcode':
            element = ZPLBarcodeElement(center_x, center_y, "123456789")
        elif element_type == 'box':
            element = ZPLBoxElement(center_x, center_y, 200, 100)
        elif element_type == 'line':
            element = ZPLLineElement(center_x, center_y, 200, 0)
        elif element_type == 'image':
            element = ZPLImageElement(center_x, center_y)
        else:
            return
        
        graphics_elem = self.canvas.add_element(element)
        graphics_elem.update_visual()
        self.modified = True
        self.update_preview()
        self.statusBar().showMessage(f"Added {element_type} element")
    
    def on_element_selected(self, element: ZPLElement):
        """Handle element selection"""
        self.property_editor.set_element(element)
    
    def on_property_changed(self):
        """Handle property changes"""
        self.modified = True
        # Update visual representation
        selected_items = self.canvas.scene.selectedItems()
        if selected_items:
            from widgets.graphics_elements import GraphicsElement
            if isinstance(selected_items[0], GraphicsElement):
                selected_items[0].update_visual()
        self.update_preview()
    
    def on_command_selected(self, command: str, data: dict):
        """Handle command selection from browser"""
        # Map commands to element types
        if command in ['^A', '^FD', '^FO']:
            self.insert_element('text')
        elif command.startswith('^B'):
            self.insert_element('barcode')
        elif command == '^GB':
            self.insert_element('box')
        elif command == '^GD':
            self.insert_element('line')
        elif command == '^XG':
            self.insert_element('image')
    
    def update_preview(self):
        """Update ZPL code preview"""
        zpl_code = self.generate_zpl_code()
        self.preview_widget.set_zpl_code(zpl_code)
    
    def update_window_title(self):
        """Update window title"""
        title = "ZPL Label Designer"
        if self.current_file:
            title += f" - {os.path.basename(self.current_file)}"
        if self.modified:
            title += " *"
        self.setWindowTitle(title)
    
    def check_save_changes(self) -> bool:
        """Check if there are unsaved changes"""
        if self.modified:
            reply = QMessageBox.question(
                self, "Unsaved Changes",
                "Do you want to save your changes?",
                QMessageBox.Save | QMessageBox.Discard | QMessageBox.Cancel
            )
            if reply == QMessageBox.Save:
                self.save_file()
                return True
            elif reply == QMessageBox.Cancel:
                return False
        return True
    
    def add_recent_file(self, filename: str):
        """Add file to recent files list"""
        if filename in self.recent_files:
            self.recent_files.remove(filename)
        self.recent_files.insert(0, filename)
        self.recent_files = self.recent_files[:10]  # Keep only 10 recent files
        self.settings.setValue('recent_files', self.recent_files)
        self.update_recent_files_menu()
    
    def update_recent_files_menu(self):
        """Update recent files menu"""
        self.recent_menu.clear()
        for filename in self.recent_files:
            if os.path.exists(filename):
                action = self.recent_menu.addAction(os.path.basename(filename))
                action.setData(filename)
                action.triggered.connect(lambda checked, f=filename: self.load_file(f))
        
        if not self.recent_files:
            self.recent_menu.addAction("No recent files").setEnabled(False)
    
    def show_about(self):
        """Show about dialog"""
        QMessageBox.about(
            self, "About ZPL Label Designer",
            "<h2>ZPL Label Designer</h2>"
            "<p>Version 1.0</p>"
            "<p>A professional desktop application for creating and editing "
            "ZPL (Zebra Programming Language) label designs.</p>"
            "<p>Compatible with Python 3.10.6 and PyQt5</p>"
            "<p>© 2024</p>"
        )
    
    def show_manual(self):
        """Show ZPL II manual information"""
        QMessageBox.information(
            self, "ZPL II Manual",
            "<h3>ZPL II Programming Manual</h3>"
            "<p>The ZPL II Programming Guide contains comprehensive information "
            "about all ZPL commands and their usage.</p>"
            "<p><b>Key Resources:</b></p>"
            "<ul>"
            "<li>ZPL Command Browser: Use the left panel to browse all available commands</li>"
            "<li>Double-click any command to see its details</li>"
            "<li>Refer to the official Zebra documentation for detailed parameter information</li>"
            "</ul>"
            "<p>Manual URL: <a href='https://www.servopack.de/support/zebra/ZPLII-Prog.pdf'>"
            "ZPL II Programming Guide</a></p>"
        )
    
    def closeEvent(self, event):
        """Handle window close event"""
        if self.check_save_changes():
            event.accept()
        else:
            event.ignore()