# مصحف - Modern Quran Viewer

A beautiful, modern Islamic-inspired Quran PDF viewer built with Python and PyQt5.

## Features

✨ **Welcome Screen**: Greets users with "مرحبا" in elegant green text - 1 second smooth fade transition  
📖 **Full-Screen PDF Display**: PDF pages scale perfectly to fit your entire window  
🔍 **Advanced Zoom Controls**: 
  - Keyboard shortcuts: `Ctrl+` to zoom in, `Ctrl-` to zoom out
  - Mouse wheel: Hold `Ctrl` + scroll for smooth zooming
  - Zoom range: 50% to 300%
📚 **Chapter Sidebar**: All 114 Surahs (Chapters) with Arabic names in an easy-to-scroll list  
🎨 **Modern Islamic Design**: Clean, minimalist interface with Islamic color scheme (green)  
🖱️ **Full Navigation**: Next/Previous buttons, chapter jumping, page indicators  
⌨️ **Keyboard Friendly**: Multiple ways to navigate and control zoom  

## Requirements

- Python 3.7+
- PyQt5
- PyMuPDF (fitz)

## Installation

1. Make sure you have Python installed
2. Create a virtual environment:
   ```bash
   python3 -m venv venv
   ```

3. Activate the virtual environment:
   - **Linux/Mac**:
     ```bash
     source venv/bin/activate
     ```
   - **Windows**:
     ```bash
     venv\Scripts\activate
     ```

4. Install dependencies:
   ```bash
   pip install -r requirements.txt
   ```

## Usage

### Easy Run (Linux/Mac)
Make the script executable and run:
```bash
chmod +x run.sh
./run.sh
```

### Manual Run
```bash
source venv/bin/activate  # or venv\Scripts\activate on Windows
python3 quran_viewer.py
```

## File Structure

```
MushafProject/
├── quran_viewer.py      # Main application (with zoom & smooth transitions)
├── mushaf.pdf           # Quran PDF file
├── requirements.txt     # Python dependencies
├── run.sh              # Launch script (Linux/Mac)
├── README.md           # This file
└── FEATURES.md         # Detailed features guide
```

## Controls & Shortcuts

### Zoom Controls
| Action | Method |
|--------|--------|
| Zoom In | `Ctrl` + `+` or click "🔍+ تكبير" or `Ctrl` + Scroll Up |
| Zoom Out | `Ctrl` + `-` or click "تصغير -🔍" or `Ctrl` + Scroll Down |
| Reset Zoom | Click "🔄 إعادة تعيين" button |

### Navigation
- **Next Page**: 
  - Click "الصفحة التالية >" button
  - Scroll UP with mouse wheel
  - Press ↑ (Up) or ← (Left) arrow
- **Previous Page**: 
  - Click "< صفحة سابقة" button
  - Scroll DOWN with mouse wheel
  - Press ↓ (Down) or → (Right) arrow
- **Jump to Chapter**: Click any chapter in the left sidebar (transfers to page + 3)
- **Zoom + Scroll**: Use `Ctrl` + mouse wheel to zoom, normal scroll for page navigation

## How to Use

1. **Launch the Application**: Run using the run script or command above
2. **Welcome Screen**: 1 second smooth transition showing "مرحبا"
3. **Main Viewer**: 
   - View Quran pages with perfect window scaling
   - Use zoom controls for detailed reading
   - Click chapters to jump between sections
   - Use scroll bars for large zoomed pages

## Customization

To modify the application, edit `quran_viewer.py`:
- Change colors: Look for `#2ecc71` (green) and `#ffffff` (white) in the stylesheet
- Adjust fonts: Modify the `QFont()` calls
- Change welcome message: Edit the text in `WelcomeScreen` class
- Adjust transition speed: Change `setDuration()` values (in milliseconds)

## Troubleshooting

**"mushaf.pdf not found" error**: Make sure the PDF file is in the same directory as the script.

**Display issues on Linux**: You may need additional libraries:
```bash
sudo apt-get install libxkbcommon-x11-0
```

**Arabic text not displaying properly**: The application uses system fonts. Make sure Arabic fonts are installed:
```bash
# Ubuntu/Debian
sudo apt-get install fonts-liberation fonts-noto-cjk
```

## Architecture Notes

- **PyQt5**: Provides the GUI framework with modern widgets
- **PyMuPDF (fitz)**: Handles PDF rendering with high-quality output at multiple zoom levels
- **QPropertyAnimation**: Smooth fade transitions between screens
- **Event Handling**: Keyboard shortcuts and mouse wheel events for intuitive control
- **Responsive Layout**: Scales to fit any window size

## What's New in This Version

✨ **Fixed Display Size**: PDF now scales perfectly to window size instead of tiny top-left corner  
🔍 **Zoom Functionality**: Multiple zoom methods (keyboard, mouse wheel, buttons)  
⚡ **Smooth Transitions**: Beautiful fade-in/fade-out animations (1 second duration)  
📏 **Zoom Range**: 50% to 300% for flexible viewing  
💾 **Zoom Persistence**: Zoom level maintained while navigating pages  

## License

Feel free to use and modify this application for personal or educational purposes.

---

*Built with ❤️ for the Ummah*

