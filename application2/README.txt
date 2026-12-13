VIETOCR APPLICATION 2

This version uses Underthesea NER + noun phrases for keyword extraction and
Google Books for book lookup. It includes its own Python runtime and OCR
model cache; it can run independently from the original application folder.

First run:
1. Double-click Start_VietOCR.bat.
2. Upload a book-cover image and select "Nhan dang va trich tu khoa".
3. Review the search phrase and select "Tim tren Google Books".

The app calls the Google Books API automatically. Internet access is required;
an API key is optional. Run Install_Underthesea.bat only if the launcher says
Underthesea is missing.

If Google returns HTTP 429, configure GOOGLE_BOOKS_API_KEY in the environment
before starting the app to use your Google Cloud project's API quota. In
PowerShell opened in this folder:

    $env:GOOGLE_BOOKS_API_KEY = "your-api-key"
    .\Start_VietOCR.bat
