from PySide6.QtWidgets import QApplication, QWidget, QMainWindow, QHBoxLayout, QLabel, QVBoxLayout, QLineEdit
from PySide6.QtGui import QPixmap, QFont
from PySide6.QtCore import Qt
from PySide6.QtSvgWidgets import QSvgWidget
import sys


class LoginWindow(QMainWindow):
    def __init__(self, controller):
        super().__init__()
        self.controller = controller
        self.setMinimumSize(1450, 870)
        centralWidget = QWidget()
        self.setCentralWidget(centralWidget)
        mainLayout = QVBoxLayout(centralWidget)
        mainLayout.setContentsMargins(0, 0, 0, 0)
        mainLayout.setSpacing(0)
        #code for title with icon

        titleBar = QWidget()
        titleBar.setFixedHeight(160)

        titleBarLayout = QHBoxLayout(titleBar)
        titleBarLayout.setContentsMargins(30, 15, 30, 15)
        titleBarLayout.setSpacing(4)

        logo = QSvgWidget("../assets/logoIcon.png")
        logo.setFixedSize(80, 80)
        #title and subtitle

        titleText = QLabel("Welcome to The On-License Housing Allocation System")
        titleFont = QFont()
        titleFont.setBold(True)
        titleFont.setPointSize(33)
        titleText.setFont(titleFont)
        titleText.setAlignment(Qt.AlignCenter)


        subtitleText = QLabel("For Authorised Officials Only")
        subtitleFont = QFont()
        subtitleFont.setPointSize(25)
        subtitleText.setFont(subtitleFont)
        subtitleText.setAlignment(Qt.AlignCenter)

        textLayout = QVBoxLayout()
        textLayout.addWidget(titleText)
        textLayout.addSpacing(30)
        textLayout.addWidget(subtitleText)
        textLayout.setAlignment(Qt.AlignCenter)

        titleBarLayout.addWidget(logo)
        titleBarLayout.addSpacing(20)
        titleBarLayout.addStretch()
        titleBarLayout.addLayout(textLayout)
        titleBarLayout.addStretch()

        content = QWidget()
        contentLayout = QVBoxLayout(content)

        # code for login using just a password
        passwordContainer = QWidget()
        passwordLayout = QVBoxLayout(passwordContainer)
        passwordLayout.setSpacing(15)
        passwordLayout.setAlignment(Qt.AlignCenter)

        passwordText = QLabel("Enter Password:")
        passwordTextFont = QFont()
        passwordTextFont.setBold(True)
        passwordTextFont.setPointSize(15)
        passwordText.setFont(passwordTextFont)
        passwordText.setAlignment(Qt.AlignLeft)

        self.passwordBox = QLineEdit()
        self.passwordBox.setEchoMode(QLineEdit.Password)
        self.passwordBox.setFixedWidth(300)
        self.passwordBox.setFixedHeight(50)
        self.passwordBox.setPlaceholderText("Password")
        self.passwordBox.returnPressed.connect(self.readPassword)

        contentLayout.addStretch()
        contentLayout.addWidget(passwordContainer, alignment=Qt.AlignCenter)
        contentLayout.addStretch()

        passwordLayout.addWidget(passwordText)
        passwordLayout.addWidget(self.passwordBox)
        mainLayout.addWidget(titleBar)
        mainLayout.addWidget(content)

    def readPassword(self):
        """
        Takes the password from the passwordBox and checks it to the correct password. It then tells the controller to change pages
        """
        password = "admin"
        passwordInput = self.passwordBox.text()
        if passwordInput == password:
            self.controller.changePage("HomePage")
        else:
            print("womp womp")






