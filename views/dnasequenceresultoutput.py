from PyQt6.QtWidgets import QWidget, QTextEdit, QVBoxLayout

class DNASequenceResultOutput(QWidget):
	def __init__(self, parent: QWidget) -> None:
		super().__init__(parent)
		self.setMinimumHeight(200)

		self.display = QTextEdit()
		self.display.setReadOnly(True)

		l = QVBoxLayout(self)
		l.addWidget(self.display)


	def SetInvalidInput(self):
		self.display.setText("Invalid DNA sequence")

	def Reset(self):
		self.display.clear()