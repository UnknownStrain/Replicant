from PyQt6.QtWidgets import QWidget, QTextEdit


class SequenceEdit(QTextEdit):
	def __init__(self, parent=None):
		super().__init__(parent)
		self.setPlaceholderText("Enter sequence in 5' to 3' order")

	def GetSequence(self, validator=None):
		return self.toPlainText()

	def Reset(self):
		self.setText(str())
