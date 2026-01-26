from PySide6.QtWidgets import QApplication
from pages.Login import LoginWindow
from pages.HomePage import HomePageWindow
from pages.ManageOffenders import ManageOffenderWindow
from pages.OffenderList import OffenderListWindow
from pages.HousingList import HousingListWindow
import sys

class appController:
    """
        Class that stores the pages in a dictionary so the active window can be changed
    """
    def __init__(self):
        self.currentWindow = None

        self.pageDict = {
            "Login": LoginWindow,
            "HomePage": HomePageWindow,
            "ManageOffenders": ManageOffenderWindow,
            "OffenderList": OffenderListWindow,
            "HousingList": HousingListWindow
        }

    def changePage(self, page2: str):
        """
        Function that changes the current window on screen
        Args:
            page2: The page you want to change to
        """
        if page2 not in self.pageDict:
            raise ValueError(f"Unknown Page name:{page2}")

        if self.currentWindow is not None:
            self.currentWindow.close()
            self.currentWindow = None

        window = self.pageDict[page2]
        self.currentWindow = window(self)
        self.currentWindow.show()




if __name__ == "__main__":

    app = QApplication(sys.argv)
    with open("themes/mainTheme.qss", "r") as file:
        app.setStyleSheet(file.read())
    controller = appController()
    controller.changePage("Login")
    app.exec()
