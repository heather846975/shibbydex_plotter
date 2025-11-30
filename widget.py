from PySide6.QtWidgets import QWidget, QPushButton, QHBoxLayout, QFileDialog
from PySide6.QtWidgets import QVBoxLayout, QLabel, QMessageBox, QCheckBox
from PySide6.QtGui import QIcon, QPixmap
import hapticPlots
import matplotlib
matplotlib.use('Qt5Agg')
matplotlib.style.use('dark_background')
import matplotlib.pyplot as plt
from matplotlib.backends.backend_qt5agg import FigureCanvasQTAgg as FigureCanvas
from matplotlib.backends.backend_qt5agg import NavigationToolbar2QT as NavigationToolbar
from matplotlib.figure import Figure
import os


class Widget(QWidget):

    def __init__(self):
        super().__init__()
        self.setWindowTitle('Haptics plotter')
        # Get the directory of this script
        script_dir = os.path.dirname(os.path.abspath(__file__))
        icon_path = os.path.join(script_dir, 'images', 'icon.jpg')
        bg_path = os.path.join(script_dir, 'images', 'bg.jpg')
        
        icon = QIcon(icon_path)
        self.setWindowIcon(icon)

        # Apply dark theme stylesheet
        self.setStyleSheet(self.get_dark_stylesheet())

        # Data storage
        self.data = None
        self.x, self.y, self.name = None, None, None
        self.plt = None
        self.bg_path = bg_path

        # Matplotlib Figure and Canvas
        self.figure = Figure()
        self.canvas = FigureCanvas(self.figure)
        self.toolbar = NavigationToolbar(self.canvas, self)
        self.ax = self.figure.add_subplot(111)

        self.mainWindow()
        self.showBackground()
        self.toolbar.hide()

    def mainWindow(self):
        self.addFile = QPushButton('Add haptic file')
        self.plotButton = QPushButton("Plot")
        self.clearData = QPushButton('Clear')
        self.interactivePlot = QPushButton('Show interactive Plot')
        self.spoilerBox = QCheckBox('Enable Spoilers')

        hLayout = QHBoxLayout()
        vLayout = QVBoxLayout()

        hLayout.addWidget(self.addFile)
        hLayout.addWidget(self.plotButton)
        hLayout.addWidget(self.clearData)
        # hLayout.addWidget(self.interactivePlot)
        hLayout.addWidget(self.spoilerBox)

        vLayout.addLayout(hLayout)
        vLayout.addWidget(self.toolbar)
        vLayout.addWidget(self.canvas)

        self.setLayout(vLayout)

        self.addFile.clicked.connect(self.addData)
        self.plotButton.clicked.connect(self.plot)
        self.clearData.clicked.connect(self.clearPlot)
        self.interactivePlot.clicked.connect(self.showInteractivePlot)

    def addData(self):
        dialog = QFileDialog()
        dialog.setWindowTitle('Add haptic file')
        fileName = dialog.getOpenFileName(self, "Open File")
        self.data = fileName[0]

    def plot(self):
        if not self.data:
            QMessageBox.critical(self, "No data", "No data found for plotting. Please add data file.", QMessageBox.Ok)
            return

        self.plt = hapticPlots.main(path=self.data)

        if not self.x:
            self.x = [self.plt[0]]
            self.y = [self.plt[1]]
            self.name = [self.plt[2]]
        else:
            self.x.append(self.plt[0])
            self.y.append(self.plt[1])
            self.name.append(self.plt[2])

        self.plotData()

    def clearPlot(self):
        self.x, self.y, self.name, self.data = None, None, None, None
        self.figure.clear()
        self.ax = self.figure.add_subplot(111)
        self.toolbar.hide()
        self.showBackground()
        self.canvas.draw()

    def showInteractivePlot(self):
        if not self.plt or not self.x:
            QMessageBox.critical(self, "Plot missing", "No plot found. Please click on 'Plot' first.", QMessageBox.Ok)
            return
        fig = Figure()
        ax = fig.add_subplot(111)

        for idx, x in enumerate(self.x):
            if self.spoilerBox.isChecked():
                ax.step(x, self.y[idx], label=self.name[idx])
            else:
                y = list(map(lambda l: int(bool(l)), self.y[idx]))
                ax.step(x, y, label=self.name[idx])

        ax.legend()
        fig.show()

    def plotData(self):
        if not self.x:
            QMessageBox.critical(self, "No data", "No data found for plotting. Please add data file.", QMessageBox.Ok)
            return

        self.figure.clear()
        self.ax = self.figure.add_subplot(111)
        self.toolbar.show()

        for idx, x in enumerate(self.x):
            if self.spoilerBox.isChecked():
                self.ax.step(x, self.y[idx], label=self.name[idx])
            else:
                y = list(map(lambda l: int(bool(l)), self.y[idx]))
                self.ax.step(x, y, label=self.name[idx])

        self.ax.legend()
        self.figure.tight_layout()
        self.canvas.draw()

    def showBackground(self):
        """Display the background image when no data is loaded."""
        if os.path.exists(self.bg_path):
            img = plt.imread(self.bg_path)
            self.ax.imshow(img, aspect='auto', extent=[0, 1, 0, 1], transform=self.ax.transAxes)
            self.ax.axis('off')
            self.figure.subplots_adjust(left=0, right=1, top=1, bottom=0)
            self.canvas.draw()

    @staticmethod
    def get_dark_stylesheet():
        """Return dark theme stylesheet"""
        return """
            QWidget {
                background-color: #1e1e1e;
                color: #ffffff;
            }
            QPushButton {
                background-color: #0d47a1;
                color: #ffffff;
                border: none;
                border-radius: 4px;
                padding: 6px 12px;
                font-weight: bold;
            }
            QPushButton:hover {
                background-color: #1565c0;
            }
            QPushButton:pressed {
                background-color: #0a3d91;
            }
            QCheckBox {
                color: #ffffff;
                spacing: 5px;
            }
            QCheckBox::indicator {
                width: 18px;
                height: 18px;
                border-radius: 3px;
            }
            QCheckBox::indicator:unchecked {
                background-color: #404040;
                border: 1px solid #666666;
            }
            QCheckBox::indicator:checked {
                background-color: #0d47a1;
                border: 1px solid #0d47a1;
            }
            QFileDialog {
                background-color: #1e1e1e;
                color: #ffffff;
            }
            QMessageBox {
                background-color: #1e1e1e;
            }
            QMessageBox QLabel {
                color: #ffffff;
            }
        """
