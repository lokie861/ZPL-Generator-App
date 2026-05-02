"""
ZPL Element Models
Data models for different ZPL label elements
"""


class ZPLElement:
    """Base class for all ZPL elements"""
    def __init__(self, element_type: str, x: int = 0, y: int = 0):
        self.element_type = element_type
        self.x = x
        self.y = y
        self.rotation = 'N'  # N, R, I, B
        self.properties = {}
        
    def to_zpl(self) -> str:
        """Convert element to ZPL command"""
        return ""
    
    def to_dict(self) -> dict:
        """Serialize element to dictionary"""
        return {
            'type': self.element_type,
            'x': self.x,
            'y': self.y,
            'rotation': self.rotation,
            'properties': self.properties
        }
    
    @staticmethod
    def from_dict(data: dict) -> 'ZPLElement':
        """Deserialize element from dictionary"""
        element_type = data['type']
        if element_type == 'text':
            return ZPLTextElement.from_dict(data)
        elif element_type == 'barcode':
            return ZPLBarcodeElement.from_dict(data)
        elif element_type == 'box':
            return ZPLBoxElement.from_dict(data)
        elif element_type == 'line':
            return ZPLLineElement.from_dict(data)
        elif element_type == 'image':
            return ZPLImageElement.from_dict(data)
        return ZPLElement(element_type)


class ZPLTextElement(ZPLElement):
    """ZPL Text Field Element"""
    def __init__(self, x: int = 0, y: int = 0, text: str = "Text"):
        super().__init__('text', x, y)
        self.text = text
        self.font = 'A'  # A-Z, 0-9
        self.height = 30
        self.width = 30
        self.properties = {
            'text': text,
            'font': 'A',
            'height': 30,
            'width': 30
        }
    
    def to_zpl(self) -> str:
        """Generate ZPL code for text field"""
        zpl = f"^FO{self.x},{self.y}"
        zpl += f"^A{self.font}{self.rotation},{self.height},{self.width}"
        zpl += f"^FD{self.text}^FS\n"
        return zpl
    
    @staticmethod
    def from_dict(data: dict) -> 'ZPLTextElement':
        elem = ZPLTextElement(data['x'], data['y'], data['properties'].get('text', 'Text'))
        elem.rotation = data['rotation']
        elem.properties = data['properties']
        elem.font = elem.properties.get('font', 'A')
        elem.height = elem.properties.get('height', 30)
        elem.width = elem.properties.get('width', 30)
        return elem


class ZPLBarcodeElement(ZPLElement):
    """ZPL Barcode Element"""
    def __init__(self, x: int = 0, y: int = 0, data: str = "123456"):
        super().__init__('barcode', x, y)
        self.data = data
        self.barcode_type = '3'  # Code 39 by default
        self.height = 100
        self.interpretation_line = 'Y'
        self.properties = {
            'data': data,
            'barcode_type': '3',
            'height': 100,
            'interpretation_line': 'Y',
            'print_interpretation_above': 'N'
        }
    
    def to_zpl(self) -> str:
        """Generate ZPL code for barcode"""
        barcode_type = self.properties.get('barcode_type', '3')
        height = self.properties.get('height', 100)
        interp_line = self.properties.get('interpretation_line', 'Y')
        interp_above = self.properties.get('print_interpretation_above', 'N')
        
        zpl = f"^FO{self.x},{self.y}"
        zpl += f"^BY2,3,{height}"
        zpl += f"^B{barcode_type}{self.rotation},N,{height},{interp_line},{interp_above}"
        zpl += f"^FD{self.data}^FS\n"
        return zpl
    
    @staticmethod
    def from_dict(data: dict) -> 'ZPLBarcodeElement':
        elem = ZPLBarcodeElement(data['x'], data['y'], data['properties'].get('data', '123456'))
        elem.rotation = data['rotation']
        elem.properties = data['properties']
        return elem


class ZPLBoxElement(ZPLElement):
    """ZPL Graphic Box Element"""
    def __init__(self, x: int = 0, y: int = 0, width: int = 200, height: int = 100):
        super().__init__('box', x, y)
        self.properties = {
            'width': width,
            'height': height,
            'thickness': 2,
            'line_color': 'B',  # B = Black, W = White
            'corner_radius': 0
        }
    
    def to_zpl(self) -> str:
        """Generate ZPL code for graphic box"""
        width = self.properties.get('width', 200)
        height = self.properties.get('height', 100)
        thickness = self.properties.get('thickness', 2)
        line_color = self.properties.get('line_color', 'B')
        corner = self.properties.get('corner_radius', 0)
        
        zpl = f"^FO{self.x},{self.y}"
        zpl += f"^GB{width},{height},{thickness},{line_color},{corner}^FS\n"
        return zpl
    
    @staticmethod
    def from_dict(data: dict) -> 'ZPLBoxElement':
        elem = ZPLBoxElement(data['x'], data['y'])
        elem.properties = data['properties']
        return elem


class ZPLLineElement(ZPLElement):
    """ZPL Graphic Line Element"""
    def __init__(self, x: int = 0, y: int = 0, width: int = 200, height: int = 0):
        super().__init__('line', x, y)
        self.properties = {
            'width': width,
            'height': height,
            'thickness': 2,
            'line_color': 'B'
        }
    
    def to_zpl(self) -> str:
        """Generate ZPL code for line"""
        width = self.properties.get('width', 200)
        height = self.properties.get('height', 0)
        thickness = self.properties.get('thickness', 2)
        line_color = self.properties.get('line_color', 'B')
        
        zpl = f"^FO{self.x},{self.y}"
        zpl += f"^GB{width},{height},{thickness},{line_color}^FS\n"
        return zpl
    
    @staticmethod
    def from_dict(data: dict) -> 'ZPLLineElement':
        elem = ZPLLineElement(data['x'], data['y'])
        elem.properties = data['properties']
        return elem


class ZPLImageElement(ZPLElement):
    """ZPL Image/Graphic Element"""
    def __init__(self, x: int = 0, y: int = 0):
        super().__init__('image', x, y)
        self.properties = {
            'image_name': 'IMAGE.GRF',
            'magnification_x': 1,
            'magnification_y': 1
        }
    
    def to_zpl(self) -> str:
        """Generate ZPL code for image recall"""
        image_name = self.properties.get('image_name', 'IMAGE.GRF')
        mag_x = self.properties.get('magnification_x', 1)
        mag_y = self.properties.get('magnification_y', 1)
        
        zpl = f"^FO{self.x},{self.y}"
        zpl += f"^XGR:{image_name},{mag_x},{mag_y}^FS\n"
        return zpl
    
    @staticmethod
    def from_dict(data: dict) -> 'ZPLImageElement':
        elem = ZPLImageElement(data['x'], data['y'])
        elem.properties = data['properties']
        return elem