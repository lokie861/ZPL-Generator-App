"""
ZPL Label Designer - Main Entry Point
A desktop application for creating and editing ZPL label designs
Compatible with Python 3.10.6 and PyQt5
"""

import sys
from PyQt5.QtWidgets import QApplication
from ui.main_window import ZPLDesignerMainWindow


def main():
    """Main application entry point"""
    app = QApplication(sys.argv)
    app.setApplicationName("ZPL Label Designer")
    app.setOrganizationName("ZPLDesigner")
    
    # Set application style
    app.setStyle('Fusion')
    
    window = ZPLDesignerMainWindow()
    window.show()
    
    sys.exit(app.exec_())


if __name__ == '__main__':
    main()