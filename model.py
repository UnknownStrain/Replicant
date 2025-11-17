from typing import Tuple, List


def CheckDNAString(dna_code: str) -> bool:
	'''Returns true if dna_code contains valid dna sequence in 5'-3', ATGC, ignore upper/lowercase and process as uppercase in all code'''
	raise NotImplementedError

class DNAInfo:
	def __init__(self, seqLength, count_A, count_T, count_G, count_C) -> None:
		self.sequenceLength = seqLength
		self.count_A = count_A
		self.count_T = count_T
		self.count_G = count_G
		self.count_C = count_C

	def GetA_percent(self) -> float:
		raise NotImplementedError
	def GetT_percent(self) -> float:
		raise NotImplementedError
	def GetG_percent(self) -> float:
		raise NotImplementedError
	def GetC_percent(self) -> float:
		raise NotImplementedError
	
	def GetSequenceLength(self) -> int:
		return self.sequenceLength
	
	
def GetDNAInfo(dna_code: str) -> DNAInfo:
	'''Returns information regarding bases of '''
	raise NotImplementedError

def DoesDNAContainsPromoter(dna_code: str) -> Tuple[bool,int]:
	'''If dna_code contains promoter sequence, return a tuple (True, position from 5' end) else (False, -1)'''
	raise NotImplementedError

def Generate_mRNASeq(dna_code: str) -> str:
	'''Returns a mRNA sequence based on dna_code'''
	raise NotImplementedError

def GenerateTranscripts(mRNA_seq: str) -> List[str]:
	'''Returns list of all RNA seq which starts with initiator and ends with stop codons'''
	raise NotImplementedError

def GeneratePolypeptideSequence(transcript: str) -> str:
	'''Return primary structure of generated protein from given mRNA transcript'''
	raise NotImplementedError
