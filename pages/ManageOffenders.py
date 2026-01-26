from PySide6.QtWidgets import QWidget, QMainWindow, QHBoxLayout, QVBoxLayout, QLabel, QPushButton, QGridLayout
from PySide6.QtGui import QPixmap, QFont, QIcon
from PySide6.QtCore import Qt

class ManageOffenderWindow(QMainWindow):
    def __init__(self, controller):
        super().__init__()
        self.controller = controller
        self.setWindowTitle("Manage Offenders")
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

        titleText = QLabel("Manage Offenders")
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

        createButton = QPushButton()
        createButton.setMinimumSize(210, 120)
        plusIcon = QPixmap("../assets/plusIcon.png")
        create = QLabel()
        create.setPixmap(plusIcon)
        createButton.setIcon(QIcon(plusIcon))
        createButton.clicked.connect(self.createOffenders)

        listButton = QPushButton()
        listButton.setMinimumSize(210, 120)
        listIcon = QPixmap("../assets/listIcon.png")
        list = QLabel()
        list.setPixmap(listIcon)
        listButton.setIcon(QIcon(listIcon))
        listButton.clicked.connect(self.listOffenders)

        searchButton = QPushButton()
        searchButton.setMinimumSize(210, 120)
        searchIcon = QPixmap("../assets/searchIcon.png")
        search = QLabel()
        search.setPixmap(searchIcon)
        searchButton.setIcon(QIcon(searchIcon))
        searchButton.clicked.connect(self.search)

        buttons = QWidget()
        buttonGrid = QGridLayout(buttons)
        buttonGrid.setContentsMargins(30, 30, 30, 30)
        buttonGrid.setHorizontalSpacing(40)
        buttonGrid.setVerticalSpacing(8)

        buttonGrid.addWidget(createButton, 0, 0, Qt.AlignHCenter)
        buttonGrid.addWidget(listButton, 0, 1, Qt.AlignHCenter)
        buttonGrid.addWidget(searchButton, 0, 2, Qt.AlignHCenter)

        buttonTextFont = QFont()
        buttonTextFont.setPointSize(16)
        buttonText1 = QLabel("Add new Offender")
        buttonText1.setAlignment(Qt.AlignHCenter)
        buttonText1.setFont(buttonTextFont)

        buttonText2 = QLabel("List Offenders")
        buttonText2.setAlignment(Qt.AlignHCenter)
        buttonText2.setFont(buttonTextFont)

        buttonText3 = QLabel("Search Offenders")
        buttonText3.setAlignment(Qt.AlignHCenter)
        buttonText3.setFont(buttonTextFont)

        buttonGrid.addWidget(buttonText1, 1, 0)
        buttonGrid.addWidget(buttonText2, 1, 1)
        buttonGrid.addWidget(buttonText3, 1, 2)

        finalButton = QWidget()
        buttonandTextBox = QVBoxLayout(finalButton)
        buttonandTextBox.addWidget(buttons)


        #final display
        mainLayout.addWidget(topBar)
        mainLayout.addWidget(line)
        mainLayout.addSpacing(100)
        mainLayout.addWidget(finalButton)
        mainLayout.addStretch()

    def createOffenders(self):
        self.controller.changePage("HousingList")

    def listOffenders(self):
        self.controller.changePage("HousingList")

    def search(self):
        self.controller.changePage("HousingList")