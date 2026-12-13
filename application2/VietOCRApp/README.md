# VietOCR Book Cover App - Underthesea edition

Standalone Streamlit application for recognizing book-cover text, extracting
title/author/publisher and Underthesea named entities/noun phrases, and
searching Google Books.

The OCR pipeline and Google Books lookup match the original `application`.
Keyword extraction uses Underthesea NER + noun phrases instead of RAKE.

## Portable application2 folder

The outer `application2` folder includes its own Python runtime and OCR model
cache. It runs independently from the neighboring `application` folder.
Start the app with `Start_VietOCR.bat`. Run `Install_Underthesea.bat` only if
the launcher reports that Underthesea is missing.

## Google Books lookup

After OCR, review or edit the suggested search phrase and select
**Tìm trên Google Books**. The app calls the Google Books volumes API once,
then locally reranks the returned books using the extracted keywords. An API
key is not required for normal use; internet access is required.

Keyword extraction uses Underthesea NER + noun phrases. The editable search
query is prefilled only with the highest-ranked extracted phrase; OCR text
groups are not added. The remaining extracted phrases rerank the results from
that same API request. Search results are cached for 10 minutes.

## Requirements

- Python 3.10 or 3.11
- Internet access on the first OCR run so PaddleOCR and VietOCR can download
  their model weights

## Run on Windows

From this folder in PowerShell:

```powershell
py -3.11 -m venv .venv
.\.venv\Scripts\Activate.ps1
python -m pip install --upgrade pip
python -m pip install -r requirements.txt
python -m streamlit run streamlit_app.py
```

Then open the local URL printed by Streamlit. Upload a book-cover image and
select **Nhận dạng và trích từ khóa** to run OCR.

If OCR reports `No module named 'torch'`, stop Streamlit, install the updated
requirements with `python -m pip install -r requirements.txt`, then start
the app again. The VietOCR package does not declare Torch as an install
dependency, so this project lists Torch and TorchVision explicitly. Setuptools
is also kept below version 81 because VietOCR's `gdown` dependency still
imports `pkg_resources`, which newer Setuptools versions removed.

For text crops with recognition confidence below `0.65`, the app retries OCR
after locally improving contrast, sharpening edges, and enlarging small text.
The original crop remains the fallback if the retry scores no better.

Google Books search uses only Underthesea-extracted phrases as the editable
query. OCR groups stay separate during extraction so adjacent text blocks are
not merged into one long phrase.
A `429` response means Google is rate-limiting requests; wait before retrying.
To use a Google Cloud project's quota, enable the Google Books API, create an
API key, and set it in PowerShell before starting Streamlit:

```powershell
$env:GOOGLE_BOOKS_API_KEY = "your-api-key"
& ".\Start_VietOCR.bat"
```

Keep the key private; do not commit it to the repository.

PaddlePaddle installation can vary by hardware. If installing its default
package is not suitable for your CPU/GPU, install the matching PaddlePaddle
build for your system before installing the remaining requirements.
