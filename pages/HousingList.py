from PySide6.QtWidgets import QApplication, QWidget, QMainWindow, QHBoxLayout, QVBoxLayout, QLabel, QPushButton, QSizePolicy
from PySide6.QtGui import QPixmap, QFont, QIcon
from PySide6.QtCore import Qt

class HousingListWindow(QMainWindow):
    def __init__(self, controller):
        super().__init__()
        self.controller = controller
        self.setWindowTitle("List of Housing")
        self.setMinimumSize(1450, 870)
        centralWidget = QWidget()
        self.setCentralWidget(centralWidget)
        mainLayout = QVBoxLayout(centralWidget)
        mainLayout.setContentsMargins(0, 0, 0, 0)
        mainLayout.setSpacing(0)

        # code for top bar
        topBar = QWidget()
        topBar.setFixedHeight(130)

        topBarLayout = QHBoxLayout(topBar)
        topBarLayout.setContentsMargins(0, 0, 0, 0)
        topBarLayout.setSpacing(4)

        logoIcon = QPixmap("../assets/logoIcon.png")
        logo = QLabel()
        logo.setPixmap(logoIcon)

        titleText = QLabel("On-License Housing Allocation System")
        titleFont = QFont()
        titleFont.setBold(True)
        titleFont.setPointSize(25)
        titleText.setFont(titleFont)
        titleText.setAlignment(Qt.AlignCenter)

        topBarLayout.addWidget(logo)
        topBarLayout.addSpacing(20)
        topBarLayout.addStretch()
        topBarLayout.addWidget(titleText)
        topBarLayout.addStretch()

        line = QWidget()
        line.setFixedHeight(10)
        line.setStyleSheet("""
                background-color: #000000;
                border-bottom: 1px solid #444
                """)
        #code for buttons


        #final display
        mainLayout.addWidget(topBar)
        mainLayout.addWidget(line)