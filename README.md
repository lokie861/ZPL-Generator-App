# ZPL Label Designer

A professional desktop application for creating and editing ZPL (Zebra Programming Language) label designs with a visual drag-and-drop interface.

![Version](https://img.shields.io/badge/version-1.0.0-blue)
![Python](https://img.shields.io/badge/python-3.10.6-green)
![License](https://img.shields.io/badge/license-MIT-orange)

## Features

### 🎨 Visual Label Design
- **Drag-and-drop interface** - Intuitive canvas for designing labels visually
- **Real-time preview** - See your label design as you create it
- **Element manipulation** - Move, resize, and edit elements directly on canvas
- **Grid and rulers** - Align elements precisely

### 📋 ZPL Command Library
- **Complete ZPL II command set** - Based on official Zebra documentation
- **Organized by category** - Text, Barcodes, Graphics, Format, Print Control
- **Search functionality** - Quickly find the command you need
- **Command details** - View format and description for each command
- **One-click insertion** - Double-click to add elements to canvas

### 🔧 Element Types
- **Text Fields** - Multiple fonts (A-Z, 0-9), adjustable size and rotation
- **Barcodes** - Code 39, Code 128, QR Code, Data Matrix, EAN, UPC, and more
- **Graphics** - Boxes, lines, circles, and images
- **Custom positioning** - Precise X,Y coordinate control
- **Rotation support** - N (normal), R (90°), I (180°), B (270°)

### 💾 File Management
- **Save/Open designs** - `.zpld` format for saving label designs
- **Recent files** - Quick access to recently edited labels
- **Export to ZPL** - Generate ZPL code files
- **Export to PRN** - Create PRN template files for printers
- **Auto-save support** - Never lose your work

### ⚙️ Properties Editor
- **Element-specific properties** - Edit all parameters for selected elements
- **Real-time updates** - Changes reflect immediately on canvas
- **Font configuration** - Choose font type, size, and style
- **Barcode settings** - Select barcode type, height, interpretation line
- **Graphic properties** - Width, height, thickness, color, corner radius

### 📱 Label Configuration
- **Multiple DPI support** - 150, 200, 300, 600 dpi
- **Custom dimensions** - Set label width and height in inches or dots
- **Print width/length** - Configure label size parameters
- **Orientation control** - Portrait or landscape

## Installation

### Prerequisites
- Python 3.10.6
- PyQt5

### Step 1: Install Python 3.10.6
If you don't have Python 3.10.6 installed:

**Windows:**
Download from [python.org](https://www.python.org/downloads/release/python-3106/)

**Linux:**
```bash
sudo apt-get update
sudo apt-get install python3.10
```

**macOS:**
```bash
brew install python@3.10
```

### Step 2: Install Dependencies
```bash
pip install PyQt5
```

### Step 3: Run the Application
```bash
python zpl_designer.py
```

## Usage Guide

### Creating a New Label

1. **Launch the application**
   - Run `python zpl_designer.py`

2. **Set label dimensions**
   - New Label dialog appears automatically
   - Select printer resolution (DPI)
   - Set width and height in inches
   - Click OK

3. **Design your label**
   - Use toolbar buttons to add elements
   - Drag elements to position them
   - Select elements to edit properties

### Adding Elements

#### Text Fields
1. Click "Text Field" button or Insert → Text Field
2. Text element appears on canvas
3. Select it to edit properties:
   - Text content
   - Font (A, B, D, E, F, G, H, 0)
   - Height and width in dots
   - Rotation (N, R, I, B)

#### Barcodes
1. Click "Barcode" button or Insert → Barcode
2. Barcode element appears on canvas
3. Select it to edit properties:
   - Barcode data
   - Type (Code 39, Code 128, QR Code, etc.)
   - Height
   - Show/hide interpretation line

#### Graphics
1. Click "Box" or "Line" button
2. Graphic element appears on canvas
3. Select it to edit properties:
   - Dimensions (width, height)
   - Line thickness
   - Corner radius (for boxes)

### Using ZPL Commands

The **ZPL Commands panel** (left side) contains all ZPL II commands organized by category:

1. **Browse commands**
   - Expand categories to see commands
   - Use search box to filter commands

2. **View command details**
   - Single-click to view description
   - See command format and parameters

3. **Add to canvas**
   - Double-click command to insert corresponding element
   - Or click "Add to Canvas" button

### Editing Properties

1. **Select an element**
   - Click on element in canvas
   - Properties panel shows element properties

2. **Edit properties**
   - Change values in Properties panel
   - Changes update in real-time on canvas

3. **Position elements**
   - Drag elements on canvas
   - Or enter exact X, Y coordinates

### Saving and Loading

#### Save Design
- File → Save (Ctrl+S)
- File → Save As (Ctrl+Shift+S)
- Saves as `.zpld` file format

#### Open Design
- File → Open (Ctrl+O)
- Select `.zpld` file
- Design loads with all elements

#### Recent Files
- File → Recent Files
- Quick access to last 10 files

### Exporting

#### Export ZPL Code
- File → Export ZPL
- Saves as `.zpl` text file
- Contains complete ZPL commands
- Ready to send to printer

#### Export PRN Template
- File → Export PRN Template
- Saves as `.prn` file
- Standard printer format
- Can be sent directly to Zebra printers

### Preview and Code

The **Preview panel** (bottom) shows:

1. **ZPL Code tab**
   - Generated ZPL commands
   - Copy button to clipboard
   - Updates automatically as you design

2. **Preview tab**
   - Visual representation (canvas serves as preview)
   - Shows how label will print

## ZPL Command Reference

### Common Text Commands
- `^A` - Scalable/Bitmapped Font
- `^FO` - Field Origin (position)
- `^FD` - Field Data (content)
- `^FS` - Field Separator
- `^CF` - Change Default Font

### Common Barcode Commands
- `^B3` - Code 39 Barcode
- `^BC` - Code 128 Barcode
- `^BQ` - QR Code Barcode
- `^BX` - Data Matrix Barcode
- `^BY` - Bar Code Field Default

### Graphics Commands
- `^GB` - Graphic Box
- `^GC` - Graphic Circle
- `^GD` - Graphic Diagonal Line
- `^GE` - Graphic Ellipse

### Label Format Commands
- `^XA` - Start Format
- `^XZ` - End Format
- `^LL` - Label Length
- `^PW` - Print Width
- `^PQ` - Print Quantity

## File Formats

### .zpld (ZPL Design)
JSON format containing:
- Label dimensions and DPI
- All element data
- Element properties
- Can be reopened and edited

Example structure:
```json
{
  "version": "1.0",
  "label_width": 800,
  "label_height": 600,
  "dpi": 200,
  "elements": [
    {
      "type": "text",
      "x": 100,
      "y": 100,
      "rotation": "N",
      "properties": {
        "text": "Hello World",
        "font": "A",
        "height": 30,
        "width": 30
      }
    }
  ]
}
```

### .zpl (ZPL Code)
Raw ZPL commands:
```
^XA
^PW800
^LL600
^FO100,100^AAN,30,30^FDHello World^FS
^XZ
```

### .prn (PRN Template)
Same as .zpl - standard Zebra printer format

## Keyboard Shortcuts

| Shortcut | Action |
|----------|--------|
| Ctrl+N | New Label |
| Ctrl+O | Open File |
| Ctrl+S | Save File |
| Ctrl+Shift+S | Save As |
| Delete | Delete Selected Element |
| Ctrl+Q | Exit Application |

## Tips and Tricks

### Precise Positioning
- Use the Properties panel to enter exact X, Y coordinates
- Label coordinates start at top-left (0, 0)
- Measurements are in dots based on printer DPI

### Understanding DPI
- **150 DPI**: 6 dots/mm - Lower resolution
- **200 DPI**: 8 dots/mm - Standard desktop printers  
- **300 DPI**: 12 dots/mm - High quality
- **600 DPI**: 24 dots/mm - Industrial printers

**Example:** 4-inch label at 200 DPI = 800 dots width

### Barcode Best Practices
- Use appropriate barcode type for your data
- Code 39: Alphanumeric, widely supported
- Code 128: High density, variable length
- QR Code: 2D, high capacity
- Always test barcodes with a scanner

### Text Sizing
- Font height and width in dots
- Larger DPI requires larger font sizes
- Standard readable size: 30-50 dots at 200 DPI

### ZPL Code Generation
- Code updates in real-time
- Copy from Preview panel
- Ready to send to printer or save as file

## Troubleshooting

### Application won't start
- Verify Python 3.10.6 is installed: `python --version`
- Install PyQt5: `pip install PyQt5`
- Check for error messages in console

### Elements not visible
- Check element is within label boundaries
- Verify label dimensions are set correctly
- Try zooming in/out with mouse wheel

### ZPL code not working on printer
- Verify printer supports ZPL II
- Check label dimensions match printer settings
- Test with simple label first
- Some commands may require specific firmware versions

### Cannot save file
- Check file permissions
- Ensure directory exists
- Try saving to different location

## Advanced Features

### Custom Fonts
- Download additional fonts from Zebra
- Use `^A@` command to call fonts by name
- TrueType and OpenType support

### Images
- Convert images to ZPL format
- Use `^GF` command for graphic fields
- Store images in printer memory

### Serialization
- Use `^SN` command for sequential numbers
- `^SF` for custom serialization
- Great for batch printing

### Templates
- Save common designs as templates
- Use `^DF` and `^XF` for format storage
- Recall formats with variable data

## Contributing

Contributions are welcome! Please feel free to submit pull requests or open issues for bugs and feature requests.

## License

MIT License - feel free to use and modify for your needs.

## Support

For ZPL command details, refer to:
- [Zebra Programming Guide](https://www.servopack.de/support/zebra/ZPLII-Prog.pdf)
- [Zebra Developer Portal](https://www.zebra.com/developers)

## Acknowledgments

- Based on ZPL II Programming Guide by Zebra Technologies
- Built with PyQt5
- Compatible with all Zebra ZPL II printers

---

**Created with ❤️ for label designers and developers**

Version 1.0.0 | Python 3.10.6 | PyQt5