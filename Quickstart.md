# ZPL Label Designer - Quick Start Guide

## Installation (3 Simple Steps)

### 1. Install Python 3.10.6
Already have it? Skip to step 2!

**Check your Python version:**
```bash
python --version
```

### 2. Install Dependencies
```bash
pip install -r requirements.txt
```

Or manually:
```bash
pip install PyQt5
```

### 3. Run the Application
```bash
python zpl_designer.py
```

## Your First Label (5 Minutes)

### Step 1: Create New Label
1. Application opens with "New Label" dialog
2. Select **200 dpi** (most common)
3. Set width: **4 inches**
4. Set height: **3 inches**
5. Click **OK**

### Step 2: Add a Text Field
1. Click the **"Text Field"** button in toolbar
2. A text box appears on canvas
3. Click on it to select
4. In Properties panel (right side), change:
   - Text: "SHIPPING LABEL"
   - Font: "D"
   - Height: 50
5. Drag it to top of label

### Step 3: Add a Barcode
1. Click the **"Barcode"** button in toolbar
2. A barcode appears on canvas
3. Click on it to select
4. In Properties panel, change:
   - Data: "123456789"
   - Type: "Code 128"
   - Height: 100
5. Drag it to middle of label

### Step 4: Add a Box
1. Click the **"Box"** button in toolbar
2. A box appears on canvas
3. Click on it to select
4. In Properties panel, change:
   - Width: 700
   - Height: 500
5. Drag it around your content

### Step 5: Save and Export
1. Click **File → Save**
2. Name it: "shipping_label.zpld"
3. Click **Save**

**Export ZPL code:**
1. Click **File → Export ZPL**
2. Name it: "shipping_label.zpl"
3. Send this file to your Zebra printer!

## The ZPL Code You Just Created

Check the **Preview panel** at bottom to see the generated ZPL:

```zpl
^XA
^PW800
^LL600
^FO100,50^ADN,50,50^FDSHIPPING LABEL^FS
^FO100,200^BY2,3,100^BCN,100,Y,N^FD123456789^FS
^FO50,50^GB700,500,2,B,0^FS
^XZ
```

## Understanding the Interface

### Main Canvas (Center)
- White area = your label
- Drag elements to position them
- Click to select, drag to move
- Mouse wheel to zoom in/out

### ZPL Commands Panel (Left)
- Browse all ZPL commands
- Search bar at top
- Double-click to add to canvas
- Shows command details

### Properties Panel (Right)
- Edit selected element
- Change text, sizes, colors
- Position (X, Y coordinates)
- Rotation settings

### Preview Panel (Bottom)
- **ZPL Code tab**: See generated code
- **Copy button**: Copy code to clipboard
- Updates automatically

### Toolbar (Top)
- New, Open, Save buttons
- Element insertion buttons
- Delete selected element

## Common Tasks

### Change Element Position
**Method 1:** Drag on canvas
**Method 2:** Properties panel → Enter X, Y coordinates

### Rotate Element
Select element → Properties panel → Rotation dropdown
- N = Normal (0°)
- R = Rotated (90°)
- I = Inverted (180°)
- B = Bottom-up (270°)

### Delete Element
Select element → Press **Delete** key
Or: Click Delete button in toolbar

### Copy ZPL Code
1. Look at Preview panel (bottom)
2. Click **"Copy ZPL Code"** button
3. Paste anywhere (Ctrl+V)

### Test on Printer
1. Export ZPL code: File → Export ZPL
2. Send to printer using:
   - Zebra Setup Utilities
   - Command line: `copy label.zpl \\printer_name`
   - Or paste into printer web interface

## Label Dimensions Guide

### Dots vs Inches

| DPI | 1 inch = | 4 inch label |
|-----|----------|--------------|
| 150 | 150 dots | 600 dots |
| 200 | 200 dots | 800 dots |
| 300 | 300 dots | 1200 dots |
| 600 | 600 dots | 2400 dots |

### Common Label Sizes

| Size | 200 DPI | 300 DPI | Use Case |
|------|---------|---------|----------|
| 2" x 1" | 400 x 200 | 600 x 300 | Small product labels |
| 4" x 3" | 800 x 600 | 1200 x 900 | Shipping labels |
| 4" x 6" | 800 x 1200 | 1200 x 1800 | Large shipping |
| 2" x 4" | 400 x 800 | 600 x 1200 | Barcode labels |

## Font Guide

| Font | Description | Size Range |
|------|-------------|------------|
| A | Default, reliable | 9x5 base |
| B | Smaller | 11x7 base |
| D | OCR-B, readable | 18x10 base |
| E | OCR-A | 28x15 base |
| F | More stylized | 26x13 base |
| 0 | Smooth scalable | Any size |

**Tip:** Font "0" is best for variable sizes!

## Barcode Types Quick Reference

### 1D Barcodes
- **Code 39**: Alphanumeric, simple, widely used
- **Code 128**: High density, numbers & letters
- **UPC-A**: Retail products (12 digits)
- **EAN-13**: International retail (13 digits)

### 2D Barcodes
- **QR Code**: URLs, large data, mobile scanning
- **Data Matrix**: Small space, high capacity
- **PDF417**: Driver licenses, boarding passes

**Pro Tip:** Use Code 128 for most applications - it's compact and reliable!

## Tips for Success

### ✅ DO:
- Start with simple designs
- Test labels before batch printing
- Use appropriate barcode for your data
- Save designs frequently
- Keep label dimensions realistic

### ❌ DON'T:
- Put elements outside label boundaries
- Make fonts too small to read (< 20 dots at 200 DPI)
- Forget to test barcodes with scanner
- Use QR codes for simple numeric data

## Need Help?

### Check ZPL Commands
1. Open ZPL Commands panel (left)
2. Search for command
3. Read description and format
4. Double-click to try it

### View Full Documentation
- Help → ZPL II Manual
- Links to official Zebra docs

### Common Issues

**Problem:** Elements disappear
**Solution:** Check if outside label boundaries, use Properties panel to move back

**Problem:** Barcode won't scan
**Solution:** Increase height, use appropriate type, test print quality

**Problem:** Text too small
**Solution:** Increase font height/width in Properties panel

**Problem:** Can't see changes
**Solution:** Check if element is selected (should have selection box)

## Next Steps

Now that you've created your first label:

1. **Experiment with layouts** - Try different arrangements
2. **Explore ZPL commands** - Browse the command library
3. **Create templates** - Save common designs
4. **Learn advanced features** - Serialization, images, custom fonts

## Example Labels to Try

### Simple Product Label
- 2" x 1" label
- Product name (Text, Font D, 30 pts)
- Barcode (Code 128, 80 pts)
- Price (Text, Font A, 25 pts)

### Shipping Label
- 4" x 6" label  
- "FROM" and "TO" boxes
- Address text fields
- Tracking barcode (Code 128)
- Company logo (Image)

### Warehouse Label
- 4" x 3" label
- Large barcode (150 pts)
- Part number
- Location code
- Date field

## Keyboard Shortcuts Reminder

- **Ctrl+N** - New Label
- **Ctrl+O** - Open
- **Ctrl+S** - Save  
- **Delete** - Delete Selected
- **Mouse Wheel** - Zoom

---

**Happy Label Designing! 🏷️**

Need more help? Check the full README.md for detailed documentation.