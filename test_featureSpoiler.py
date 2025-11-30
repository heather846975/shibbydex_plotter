import pytest
from pytestqt.qtbot import QtBot
from PySide6.QtWidgets import QApplication
from PySide6.QtCore import Qt
from widget import Widget
from unittest.mock import patch

app = QApplication([])

@pytest.fixture
def mainWindow(qtbot: QtBot):
    window = Widget()
    qtbot.addWidget(window)
    return window

def test_noSpoilerTest(mainWindow, qtbot):
    
    # Check the case for no spoiler condition
    mainWindow.data = r"D:\deepconv-chess-master\Images\Domina\L.A.T.E.X\L.A.T.E.X..txt"
    qtbot.mouseClick(mainWindow.plotButton, Qt.LeftButton)
    pixmap = mainWindow.img.pixmap()
    image = pixmap.toImage()
    print(type(image))
    