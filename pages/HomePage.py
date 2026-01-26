from PySide6.QtWidgets import QApplication, QWidget, QMainWindow, QHBoxLayout, QVBoxLayout, QLabel, QPushButton, QGridLayout
from PySide6.QtGui import QPixmap, QFont, QIcon
from PySide6.QtCore import Qt

class HomePageWindow(QMainWindow):
    def __init__(self, controller):
        super().__init__()
        self.controller = controller
        self.setWindowTitle("Home Page")
        self.setMinimumSize(1450, 870)
        centralWidget = QWidget()
        self.setCentralWidget(centralWidget)
        mainLayout = QVBoxLayout(centralWidget)
        mainLayout.setContentsMargins(0, 0, 0, 0)
        mainLayout.setSpacing(0)
        #code for top bar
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


        #code for log out

        logOutTextFont = QFont()
        logOutTextFont.setPointSize(12)
        logOut = QPushButton("<--- Log Out")
        logOut.setFont(logOutTextFont)
        logOut.setMinimumSize(180,80)

        logOut.clicked.connect(self.logOutFunc)

        #code for 3 buttons
        manageButton = QPushButton()
        manageButton.setMinimumSize(210, 120)
        personIcon = QPixmap("../assets/personIcon.png")
        manage = QLabel()
        manage.setPixmap(personIcon)
        manageButton.setIcon(QIcon(personIcon))
        manageButton.clicked.connect(self.manageOffenders)

        listButton = QPushButton()
        listButton.setMinimumSize(210, 120)
        listIcon = QPixmap("../assets/listIcon.png")
        list = QLabel()
        list.setPixmap(listIcon)
        listButton.setIcon(QIcon(listIcon))
        listButton.clicked.connect(self.listOffenders)

        viewButton = QPushButton()
        viewButton.setMinimumSize(210, 120)
        housingIcon = QPixmap("../assets/housingIcon.png")
        view = QLabel()
        view.setPixmap(housingIcon)
        viewButton.setIcon(QIcon(housingIcon))
        viewButton.clicked.connect(self.viewHousing)

        buttons = QWidget()
        centralButtonLayout = QGridLayout(buttons)
        centralButtonLayout.setContentsMargins(30, 30, 30, 30)
        centralButtonLayout.setHorizontalSpacing(40)
        centralButtonLayout.setVerticalSpacing(8)

        centralButtonLayout.addWidget(manageButton, 0, 0, Qt.AlignHCenter)
        centralButtonLayout.addWidget(listButton, 0, 1, Qt.AlignHCenter)
        centralButtonLayout.addWidget(viewButton, 0, 2, Qt.AlignHCenter)

        buttonTextFont = QFont()
        buttonTextFont.setPointSize(16)
        buttonText1 = QLabel("Manage Offenders")
        buttonText1.setAlignment(Qt.AlignHCenter)
        buttonText1.setFont(buttonTextFont)

        buttonText2 = QLabel("List Offenders")
        buttonText2.setAlignment(Qt.AlignHCenter)
        buttonText2.setFont(buttonTextFont)

        buttonText3 = QLabel("View Housing")
        buttonText3.setAlignment(Qt.AlignHCenter)
        buttonText3.setFont(buttonTextFont)

        centralButtonLayout.addWidget(buttonText1, 1, 0)
        centralButtonLayout.addWidget(buttonText2, 1, 1)
        centralButtonLayout.addWidget(buttonText3, 1, 2)

        finalButton = QWidget()
        buttonandTextBox = QVBoxLayout(finalButton)
        buttonandTextBox.addWidget(buttons)

        #layout code
        logOutBox = QWidget()
        logOutLayout = QVBoxLayout(logOutBox)
        logOutLayout.setContentsMargins(20, 20, 20, 20)
        logOutLayout.setAlignment(Qt.AlignTop | Qt.AlignLeft)
        logOutLayout.addWidget(logOut)

        mainLayout.addWidget(topBar)
        mainLayout.addWidget(line)
        mainLayout.addWidget(logOutBox)
        mainLayout.addSpacing(100)
        mainLayout.addWidget(finalButton)
        mainLayout.addStretch()

    def logOutFunc(self):
        self.controller.changePage("Login")

    def manageOffenders(self):
        self.controller.changePage("ManageOffenders")

    def listOffenders(self):
        self.controller.changePage("OffenderList")

    def viewHousing(self):
        self.controller.changePage("HousingList")


