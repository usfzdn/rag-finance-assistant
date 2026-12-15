import pymupdf
import os
import pymupdf4llm
from pymupdf4llm.ocr import OCRMode



dir_fr = "data/raw/fr/"
dir_en = "data/raw/en/"

#print(pymupdf.open(dir_fr+"bam_supervision_2025.pdf")[4].get_text())
#print(pymupdf4llm.to_markdown(dir_fr+"bam_supervision_2025.pdf", pages = [4], use_ocr = OCRMode.NEVER, header = False, footer = False))

#print(pymupdf.open(dir_en+"capital.pdf")[9].get_text())

print(pymupdf4llm.to_markdown(dir_en+"capital.pdf", pages = [9], use_ocr = OCRMode.NEVER, header = False, footer = False))

