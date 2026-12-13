VIETOCR APPLICATION 2 — SOURCE EDITION

This folder contains the source code for the Streamlit book-cover recognition
application. It uses PaddleOCR for text detection, VietOCR for text recognition,
Underthesea NER + noun phrases for keyword extraction, and Google Books for lookup.

To run this source edition, install Python 3.11 and follow the instructions in
VietOCRApp/README.md. The source-only repository does not include the portable
Python runtime, installed packages, DLL files, OCR model weights, or model cache.

The Start_VietOCR.bat and Install_Underthesea.bat files in the parent folder
belong to the separate portable package. They expect application2/Python and
application2/models directories, which are not included in this source edition.
