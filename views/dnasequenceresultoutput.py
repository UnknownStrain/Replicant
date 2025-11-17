from PyQt6.QtWidgets import QWidget, QTextEdit, QVBoxLayout

class DNASequenceResultOutput(QWidget):
	def __init__(self, parent: QWidget) -> None:
		super().__init__(parent)
		self.setMinimumHeight(200)

		self.display = QTextEdit()
		self.display.setReadOnly(True)

		l = QVBoxLayout(self)
		l.addWidget(self.display)

	def Add_mRNASeq(self, mRNA_seq: str):
		self.display.insertHtml(f"mRNA strand:<br>" \
		"<i>5'</i>&nbsp;{mRNA_seq} 3'")

	def SetInvalidInput(self):
		self.display.setText("Invalid DNA sequence")

	def Reset(self):
		self.display.clear()