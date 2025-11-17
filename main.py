from PyQt6.QtWidgets import QApplication
from views.mainWindow import Replicant


if __name__ == '__main__':
	import sys
	app = QApplication(sys.argv)

	main = Replicant()
	main.show()

	app.exec()
