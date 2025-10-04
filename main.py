try:
	from PySide6 import QtCore, QtGui, QtWidgets
	from shiboken6 import wrapInstance
except:
	from PySide2 import QtCore, QtGui, QtWidgets
	from shiboken2 import wrapInstance
import maya.OpenMayaUI as omui

ROOT_RESOURCE_DIR = 'C:/Users/ICT68/Documents/maya/2025/scripts/myStyleTool/resources'

class MyStyleToolDialog(QtWidgets.QDialog):
	def __init__(self, parent=None):
		super().__init__(parent)

		self.setWindowTitle('My Tool')
		self.resize(300,100)

		self.mainLayout = QtWidgets.QVBoxLayout()
		self.setLayout(self.mainLayout)
		self.setStyleSheet('background-color: qlineargradient(x1:0, y1:0, x2:0, y2:1, stop:0 #4f82c4, stop:1 #2b619e);')

		self.imageLabel = QtWidgets.QLabel()
		self.imagePixmap = QtGui.QPixmap(f"{ROOT_RESOURCE_DIR}/images/smile.png")
		scaled_pixmap = self.imagePixmap.scaled(
			QtCore.QSize(128,128),
			QtCore.Qt.KeepAspectRatio,
			QtCore.Qt.SmoothTransformation
		)
		
		self.imageLabel.setPixmap(scaled_pixmap)
		self.imageLabel.setAlignment(QtCore.Qt.AlignCenter)

		self.mainLayout.addWidget(self.imageLabel)

		self.nameLayout = QtWidgets.QHBoxLayout()
		self.mainLayout.addLayout(self.nameLayout)

		# self.nameIconLabel = QtWidgets.QLabel()
		# self.nameIconPixmap = QtGui.QPixmap(f"{ROOT_RESOURCE_DIR}/icons/torus.png")
		# torus_scaled_pixmap = self.nameIconPixmap.scaled(
		# 	QtCore.QSize(16,16),
		# 	QtCore.Qt.KeepAspectRatio,
		# 	QtCore.Qt.SmoothTransformation
		# )
		# self.nameIconLabel.setPixmap(torus_scaled_pixmap)
		self.nameButton = QtWidgets.QPushButton('Name:')
		self.nameButton.setFlat(True)
		self.nameButton.setReadOnly(True)
		self.nameButton.setIcon(QtGui.QIcon(f"{ROOT_RESOURCE_DIR}/icons/torus.png"))

		# self.nameLabel.setStyleSheet(
		# 	'''
		# 		QLabel {
		# 			color: white;
		# 		}
		# 	'''
		# )
		self.nameLineEdit = QtWidgets.QLineEdit()
		self.nameLineEdit.setStyleSheet(
			'''
				QLineEdit {
					color: navy;
					font-family: Papyrus;
					font-size: 16px;
					background-color: white;
					border-radius: 10px;
					font-weight: bold;
				}
			'''
		)
		self.nameLayout.addWidget(self.nameButton)
		self.nameLayout.addWidget(self.nameLineEdit)

		self.buttonLayout = QtWidgets.QHBoxLayout()
		self.mainLayout.addLayout(self.buttonLayout)
		self.createButton = QtWidgets.QPushButton('Create')
		self.createButton.setStyleSheet(
			'''
				QPushButton {
					background-color: #D95138;
					color: white;
					border-radius: 10px;
					font-size: 16px;
					padding: 8px;
					font-family: Papyrus;
					font-weight: bold;
				}
				QPushButton:hover {
					background-color: qlineargradient(x1:0, y1:0, x2:1, y2:1, stop:0 red, stop:1 blue);
				}
				QPushButton:pressed {
					background-color: navy;
				}
			'''
		)
		self.cancelButton = QtWidgets.QPushButton('Cancel')
		self.buttonLayout.addWidget(self.createButton)
		self.buttonLayout.addWidget(self.cancelButton)

		self.mainLayout.addStretch()

def run():
	global ui
	try:
		ui.close()
	except:
		pass

	ptr = wrapInstance(int(omui.MQtUtil.mainWindow()), QtWidgets.QWidget)
	ui = MyStyleToolDialog(parent=ptr)
	ui.show()