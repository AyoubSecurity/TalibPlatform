#!/usr/bin/env python3
"""
Modern Quranic PDF Viewer
A beautiful Islamic-inspired Quran reader with chapter navigation
"""

import sys
from pathlib import Path
from PyQt5.QtWidgets import (
    QApplication, QMainWindow, QWidget, QVBoxLayout, QHBoxLayout,
    QLabel, QListWidget, QListWidgetItem, QStackedWidget, QScrollArea
)
from PyQt5.QtGui import QFont, QColor, QPixmap, QIcon
from PyQt5.QtCore import Qt, QTimer, QSize, QPropertyAnimation, QEasingCurve
from PyQt5.QtPrintSupport import QPrinter
import fitz  # PyMuPDF for PDF rendering


# Quranic Chapters Data (Surahs) with Page Numbers
# Format: (Surah Name, Number, Starting Page)
SURAHS = [
    ("الفاتحة", 1, 1),
    ("البقرة", 2, 2),
    ("آل عمران", 3, 50),
    ("النساء", 4, 77),
    ("المائدة", 5, 106),
    ("الأنعام", 6, 128),
    ("الأعراف", 7, 151),
    ("الأنفال", 8, 177),
    ("التوبة", 9, 187),
    ("يونس", 10, 208),
    ("هود", 11, 221),
    ("يوسف", 12, 235),
    ("الرعد", 13, 249),
    ("إبراهيم", 14, 258),
    ("الحجر", 15, 266),
    ("النحل", 16, 272),
    ("الإسراء", 17, 285),
    ("الكهف", 18, 293),
    ("مريم", 19, 305),
    ("طه", 20, 312),
    ("الأنبياء", 21, 320),
    ("الحج", 22, 330),
    ("المؤمنون", 23, 336),
    ("النور", 24, 342),
    ("الفرقان", 25, 350),
    ("الشعراء", 26, 356),
    ("النمل", 27, 365),
    ("القصص", 28, 372),
    ("العنكبوت", 29, 381),
    ("الروم", 30, 389),
    ("لقمان", 31, 395),
    ("السجدة", 32, 401),
    ("الأحزاب", 33, 405),
    ("سبأ", 34, 415),
    ("فاطر", 35, 422),
    ("يس", 36, 427),
    ("الصافات", 37, 432),
    ("ص", 38, 440),
    ("الزمر", 39, 445),
    ("غافر", 40, 452),
    ("فصلت", 41, 460),
    ("الشورى", 42, 467),
    ("الزخرف", 43, 472),
    ("الدخان", 44, 480),
    ("الجاثية", 45, 483),
    ("الأحقاف", 46, 486),
    ("محمد", 47, 492),
    ("الفتح", 48, 496),
    ("الحجرات", 49, 499),
    ("ق", 50, 502),
    ("الذاريات", 51, 505),
    ("الطور", 52, 508),
    ("النجم", 53, 511),
    ("القمر", 54, 514),
    ("الرحمن", 55, 517),
    ("الواقعة", 56, 520),
    ("الحديد", 57, 523),
    ("المجادلة", 58, 528),
    ("الحشر", 59, 531),
    ("الممتحنة", 60, 534),
    ("الصف", 61, 537),
    ("الجمعة", 62, 539),
    ("المنافقون", 63, 541),
    ("التغابن", 64, 543),
    ("الطلاق", 65, 545),
    ("التحريم", 66, 547),
    ("الملك", 67, 549),
    ("القلم", 68, 551),
    ("الحاقة", 69, 554),
    ("المعارج", 70, 556),
    ("نوح", 71, 558),
    ("الجن", 72, 560),
    ("المزمل", 73, 562),
    ("المدثر", 74, 563),
    ("القيامة", 75, 564),
    ("الإنسان", 76, 566),
    ("المرسلات", 77, 568),
    ("النبأ", 78, 570),
    ("النازعات", 79, 572),
    ("عبس", 80, 574),
    ("التكوير", 81, 575),
    ("الإنفطار", 82, 576),
    ("المطففين", 83, 577),
    ("الانشقاق", 84, 578),
    ("البروج", 85, 579),
    ("الطارق", 86, 580),
    ("الأعلى", 87, 581),
    ("الغاشية", 88, 582),
    ("الفجر", 89, 583),
    ("البلد", 90, 584),
    ("الشمس", 91, 585),
    ("الليل", 92, 586),
    ("الضحى", 93, 587),
    ("الشرح", 94, 587),
    ("التين", 95, 588),
    ("العلق", 96, 588),
    ("القدر", 97, 589),
    ("البينة", 98, 589),
    ("الزلزلة", 99, 590),
    ("العاديات", 100, 590),
    ("القارعة", 101, 591),
    ("التكاثر", 102, 591),
    ("العصر", 103, 592),
    ("الهمزة", 104, 592),
    ("الفيل", 105, 592),
    ("قريش", 106, 593),
    ("الماعون", 107, 593),
    ("الكوثر", 108, 593),
    ("الكافرون", 109, 594),
    ("النصر", 110, 594),
    ("الكهيعص", 111, 594),
    ("الإخلاص", 112, 595),
    ("الفلق", 113, 595),
    ("الناس", 114, 595),
]


class WelcomeScreen(QWidget):
    """Welcome screen with greeting animation"""
    
    transition_complete = None
    
    def __init__(self):
        super().__init__()
        self.init_ui()
        
    def init_ui(self):
        self.setStyleSheet("background-color: white;")
        layout = QVBoxLayout()
        layout.setAlignment(Qt.AlignCenter)
        layout.setSpacing(0)
        
        # Welcome text label
        self.welcome_label = QLabel("مرحبا")
        self.welcome_label.setAlignment(Qt.AlignCenter)
        
        # Set Arabic font
        font = QFont("Arial", 72, QFont.Bold)
        font.setStyleStrategy(QFont.PreferAntialias)
        self.welcome_label.setFont(font)
        self.welcome_label.setStyleSheet("color: #2ecc71; letter-spacing: 2px;")
        
        layout.addWidget(self.welcome_label)
        self.setLayout(layout)
        
    def start_fade_out(self):
        """Start fade out animation"""
        self.anim = QPropertyAnimation(self, b"windowOpacity")
        self.anim.setDuration(1000)  # 1 second
        self.anim.setStartValue(1.0)
        self.anim.setEndValue(0.0)
        self.anim.setEasingCurve(QEasingCurve.InOutQuad)
        self.anim.finished.connect(self.close)
        self.anim.start()


class QuranViewer(QMainWindow):
    """Main Quran viewer window with zoom support"""
    
    def __init__(self):
        super().__init__()
        self.pdf_path = Path("mushaf.pdf")
        self.pdf_doc = None
        self.current_page = 0
        self.zoom_level = 1.0
        self.init_pdf()
        self.init_ui()
        self.setWindowOpacity(0.0)  # Start transparent for fade-in
        self.start_fade_in()
        
    def init_pdf(self):
        """Initialize PDF document"""
        if self.pdf_path.exists():
            self.pdf_doc = fitz.open(str(self.pdf_path))
        else:
            print(f"Error: {self.pdf_path} not found!")
            
    def init_ui(self):
        """Initialize the main user interface"""
        self.setWindowTitle("مصحف - Quran Viewer")
        self.showMaximized()  # Open in maximized fullscreen mode
        
        # Set application icon and style
        self.setStyleSheet("""
            QMainWindow {
                background-color: #f8f9fa;
            }
            QListWidget {
                background-color: #ffffff;
                border-right: 2px solid #e0e0e0;
                font-size: 14px;
            }
            QListWidget::item:hover {
                background-color: #e8f5e9;
            }
            QListWidget::item:selected {
                background-color: #2ecc71;
                color: white;
            }
            QScrollBar:vertical {
                background-color: #f0f0f0;
                width: 12px;
                border-radius: 6px;
            }
            QScrollBar::handle:vertical {
                background-color: #2ecc71;
                border-radius: 6px;
                min-height: 20px;
            }
            QScrollBar::handle:vertical:hover {
                background-color: #27ae60;
            }
        """)
        
        # Main container
        main_widget = QWidget()
        main_layout = QHBoxLayout()
        main_layout.setContentsMargins(0, 0, 0, 0)
        main_layout.setSpacing(0)
        
        # Left sidebar with chapters
        sidebar = QWidget()
        sidebar_layout = QVBoxLayout()
        sidebar_layout.setContentsMargins(10, 10, 10, 10)
        
        # Chapter list header
        header = QLabel("السور\n(Chapters)")
        header.setAlignment(Qt.AlignCenter)
        header_font = QFont("Arial", 16, QFont.Bold)
        header.setFont(header_font)
        header.setStyleSheet("color: #2ecc71; margin-bottom: 10px;")
        sidebar_layout.addWidget(header)
        
        # Chapter list
        self.chapter_list = QListWidget()
        self.chapter_list.itemClicked.connect(self.on_chapter_selected)
        
        for idx, (name, surah_num, page_num) in enumerate(SURAHS):
            item_text = f"{surah_num}. {name} (ص {page_num})"
            item = QListWidgetItem(item_text)
            item.setData(Qt.UserRole, page_num)  # Store page number
            # Set RTL text direction
            item.setTextAlignment(Qt.AlignRight)
            self.chapter_list.addItem(item)
        
        # Set chapter list font
        list_font = QFont("Arial", 12)
        self.chapter_list.setFont(list_font)
        sidebar_layout.addWidget(self.chapter_list)
        sidebar.setLayout(sidebar_layout)
        sidebar.setMaximumWidth(280)
        sidebar.setStyleSheet("background-color: #fafafa;")
        
        # Right side - PDF viewer
        viewer_widget = QWidget()
        viewer_layout = QVBoxLayout()
        viewer_layout.setContentsMargins(10, 10, 10, 10)
        
        # PDF display area
        self.pdf_label = QLabel()
        self.pdf_label.setAlignment(Qt.AlignCenter)
        self.pdf_label.setStyleSheet("background-color: white; border: 1px solid #ddd;")
        self.pdf_label.setMinimumSize(400, 600)
        self.pdf_label.setSizePolicy(self.pdf_label.sizePolicy().Expanding, self.pdf_label.sizePolicy().Expanding)
        
        self.scroll_area = QScrollArea()
        self.scroll_area.setWidget(self.pdf_label)
        self.scroll_area.setWidgetResizable(True)
        self.scroll_area.setStyleSheet("""
            QScrollArea {
                border: none;
            }
            QScrollBar:vertical {
                background-color: #f0f0f0;
                width: 12px;
                border-radius: 6px;
            }
            QScrollBar::handle:vertical {
                background-color: #2ecc71;
                border-radius: 6px;
                min-height: 20px;
            }
            QScrollBar:horizontal {
                background-color: #f0f0f0;
                height: 12px;
                border-radius: 6px;
            }
            QScrollBar::handle:horizontal {
                background-color: #2ecc71;
                border-radius: 6px;
                min-width: 20px;
            }
        """)
        
        # Install event filter for mouse wheel zoom
        self.scroll_area.wheelEvent = self.handle_scroll_event
        
        viewer_layout.addWidget(self.scroll_area)
        
        # Navigation and zoom buttons layout
        control_layout = QHBoxLayout()
        
        prev_btn = self.create_button("< صفحة سابقة", self.show_previous_page)
        next_btn = self.create_button("الصفحة التالية >", self.show_next_page)
        zoom_in_btn = self.create_button("🔍+ تكبير", self.zoom_in)
        zoom_out_btn = self.create_button("تصغير -🔍", self.zoom_out)
        reset_zoom_btn = self.create_button("🔄 إعادة تعيين", self.reset_zoom)
        
        self.page_label = QLabel("Page 1")
        self.page_label.setAlignment(Qt.AlignCenter)
        self.page_label.setStyleSheet("color: #555; font-size: 12px;")
        
        self.zoom_label = QLabel("100%")
        self.zoom_label.setAlignment(Qt.AlignCenter)
        self.zoom_label.setStyleSheet("color: #2ecc71; font-size: 12px; font-weight: bold;")
        
        control_layout.addWidget(prev_btn)
        control_layout.addWidget(next_btn)
        control_layout.addSpacing(10)
        control_layout.addWidget(zoom_out_btn)
        control_layout.addWidget(zoom_in_btn)
        control_layout.addWidget(reset_zoom_btn)
        control_layout.addSpacing(10)
        control_layout.addWidget(self.zoom_label)
        control_layout.addStretch()
        control_layout.addWidget(self.page_label)
        
        viewer_layout.addLayout(control_layout)
        viewer_widget.setLayout(viewer_layout)
        
        # Add sidebar and viewer to main layout
        main_layout.addWidget(sidebar, 1)
        main_layout.addWidget(viewer_widget, 3)
        
        main_widget.setLayout(main_layout)
        self.setCentralWidget(main_widget)
        
        # Display first page
        self.display_page(0)
        
    def start_fade_in(self):
        """Start fade in animation"""
        self.anim = QPropertyAnimation(self, b"windowOpacity")
        self.anim.setDuration(1000)  # 1 second
        self.anim.setStartValue(0.0)
        self.anim.setEndValue(1.0)
        self.anim.setEasingCurve(QEasingCurve.InOutQuad)
        self.anim.start()
        
    def create_button(self, text, callback):
        """Create a styled button"""
        from PyQt5.QtWidgets import QPushButton
        btn = QPushButton(text)
        btn.setStyleSheet("""
            QPushButton {
                background-color: #2ecc71;
                color: white;
                border: none;
                padding: 8px 12px;
                border-radius: 5px;
                font-size: 11px;
                font-weight: bold;
            }
            QPushButton:hover {
                background-color: #27ae60;
            }
            QPushButton:pressed {
                background-color: #229954;
            }
        """)
        btn.setFont(QFont("Arial", 9))
        btn.clicked.connect(callback)
        return btn
        
    def handle_scroll_event(self, event):
        """Handle mouse wheel scroll for zoom and page navigation"""
        if event.modifiers() & Qt.ControlModifier:
            # Ctrl + scroll = zoom
            if event.angleDelta().y() > 0:
                self.zoom_in()
            else:
                self.zoom_out()
            event.accept()
        else:
            # Normal scroll = page navigation
            if event.angleDelta().y() > 0:
                # Scroll UP = next page
                self.show_next_page()
            else:
                # Scroll DOWN = previous page
                self.show_previous_page()
            event.accept()
            
    def keyPressEvent(self, event):
        """Handle keyboard shortcuts and arrow key navigation"""
        if event.modifiers() & Qt.ControlModifier:
            # Ctrl + +/- = zoom
            if event.key() == Qt.Key_Plus or event.key() == Qt.Key_Equal:
                self.zoom_in()
                event.accept()
            elif event.key() == Qt.Key_Minus:
                self.zoom_out()
                event.accept()
        else:
            # Arrow key navigation
            if event.key() == Qt.Key_Up or event.key() == Qt.Key_Left:
                # Up or Left arrow = next page
                self.show_next_page()
                event.accept()
            elif event.key() == Qt.Key_Down or event.key() == Qt.Key_Right:
                # Down or Right arrow = previous page
                self.show_previous_page()
                event.accept()
        super().keyPressEvent(event)
        
    def zoom_in(self):
        """Increase zoom level"""
        self.zoom_level = min(self.zoom_level + 0.2, 3.0)
        self.display_page(self.current_page)
        
    def zoom_out(self):
        """Decrease zoom level"""
        self.zoom_level = max(self.zoom_level - 0.2, 0.5)
        self.display_page(self.current_page)
        
    def reset_zoom(self):
        """Reset zoom to 100%"""
        self.zoom_level = 1.0
        self.display_page(self.current_page)
        
    def display_page(self, page_num):
        """Display a PDF page"""
        if not self.pdf_doc or page_num < 0 or page_num >= self.pdf_doc.page_count:
            return
            
        self.current_page = page_num
        
        # Render page to image with zoom applied
        page = self.pdf_doc[page_num]
        # Higher zoom for better quality
        zoom_matrix = fitz.Matrix(2 * self.zoom_level, 2 * self.zoom_level)
        pix = page.get_pixmap(matrix=zoom_matrix)
        
        # Convert to QPixmap
        img_data = pix.tobytes("ppm")
        pixmap = QPixmap()
        pixmap.loadFromData(img_data, "PPM")
        
        # Set pixmap
        self.pdf_label.setPixmap(pixmap)
        
        # Update zoom label
        zoom_percent = int(self.zoom_level * 100)
        self.zoom_label.setText(f"{zoom_percent}%")
        
        # Update page label
        self.page_label.setText(f"Page {page_num + 1} / {self.pdf_doc.page_count}")
        
    def show_previous_page(self):
        """Show previous page"""
        if self.current_page > 0:
            self.display_page(self.current_page - 1)
            
    def show_next_page(self):
        """Show next page"""
        if self.pdf_doc and self.current_page < self.pdf_doc.page_count - 1:
            self.display_page(self.current_page + 1)
            
    def on_chapter_selected(self, item):
        """Handle chapter selection - navigate to chapter's starting page + 3"""
        page_num = item.data(Qt.UserRole)
        
        if self.pdf_doc and page_num:
            # Add 3 pages to the result (page numbers stay the same, but transfer +3)
            adjusted_page = page_num + 3
            # Convert to 0-indexed
            page_index = max(0, adjusted_page - 1)
            page_index = min(page_index, self.pdf_doc.page_count - 1)
            self.display_page(page_index)


class QuranApplication(QApplication):
    """Main application class"""
    
    def __init__(self, argv):
        super().__init__(argv)
        self.show_splash_screen()
        
    def show_splash_screen(self):
        """Show welcome screen with transition"""
        self.welcome_screen = WelcomeScreen()
        self.welcome_screen.showFullScreen()
        
        # Timer to transition to main viewer after 1 second
        self.timer = QTimer()
        self.timer.setSingleShot(True)
        self.timer.timeout.connect(self.transition_to_main)
        self.timer.start(1000)  # 1 second
        
    def transition_to_main(self):
        """Transition from welcome screen to main viewer with fade effect"""
        self.welcome_screen.start_fade_out()
        
        # Show main window after fade begins
        QTimer.singleShot(500, self.show_main_window)
        
    def show_main_window(self):
        """Show the main viewer window"""
        self.main_window = QuranViewer()
        self.main_window.show()


def main():
    app = QuranApplication(sys.argv)
    sys.exit(app.exec_())


if __name__ == "__main__":
    main()
