import model
import logging


logger = logging.getLogger('DNASeqController')

class DNASeqController:
	#def __init__(self, model, )
	def __init__(self, view) -> None:
		from views.mainWindow import DNASeqView
		self.view: DNASeqView = view
		self.view.controller = self

	def OnInputSequenceChanged(self):
		pass

	def OnCompute(self, seq):
		self.view.ui.resultOutput.Reset()
		try:
			ok = model.CheckDNAString(seq)
			if not ok:
				self.view.ui.resultOutput.SetInvalidInput()
				return
			# dnaInfo = model.GetDNAInfo(seq)
			mRNA = model.Generate_mRNASeq(seq)
			self.view.ui.resultOutput.Add_mRNASeq(mRNA)
			
		except NotImplementedError as e:
			logger.exception(e)

	def OnReset(self):
		self.view.ui.resultOutput.Reset()
