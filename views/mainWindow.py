from PyQt6.QtWidgets import QMainWindow, QWidget, QTabWidget
from PyQt6.QtCore import pyqtSlot

from controllers.dna_seq_controller import DNASeqController


class DNASeqView(QWidget):
	def __init__(self, parent: QWidget | None = None) -> None:
		super().__init__(parent)
		self.controller: DNASeqController|None = None

		from . import dna_seq_view
		self.ui = dna_seq_view.Ui_Form()
		self.ui.setupUi(self)

	@pyqtSlot()
	def OnComputePressed(self):
		if self.controller:
			self.controller.OnCompute(self.ui.sequenceEdit.GetSequence())

	@pyqtSlot()
	def OnResetPressed(self):
		self.ui.resultOutput.Reset()
		self.ui.sequenceEdit.Reset()




class Replicant(QMainWindow):
	def __init__(self, parent: QWidget | None = None) -> None:
		super().__init__(parent)
		toolList = QTabWidget()
		toolList.setTabPosition(QTabWidget.TabPosition.West)
		self.setCentralWidget(toolList)

		# DNA seq
		dna_seq_view = DNASeqView()
		self.dna_seq_controller = DNASeqController(dna_seq_view)
		toolList.addTab(dna_seq_view, "DNA Sequencer")
