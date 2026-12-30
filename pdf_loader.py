
from pypdf import PdfReader
from pathlib import Path

# Get the current project directory
BASE_DIR = Path(__file__).resolve().parent

# Define the PDF file path
PDF_PATH = BASE_DIR / "data" / "sorting.pdf"


def extract_text_from_pdf(pdf_path):

    # Open the PDF file
    reader = PdfReader(pdf_path)

    # Store extracted text from all pages
    extracted_text = ""

    # Read each page
    for page_number, page in enumerate(reader.pages, start=1):

        print(f"Extracting page {page_number}...")

        # Extract text from the current page
        text = page.extract_text()

        if text:
            extracted_text += text + "\n"

    return extracted_text


if __name__ == "__main__":

    print("Starting PDF extraction...")

    text = extract_text_from_pdf(PDF_PATH)

    print("\nPDF extraction completed!")

    print("\nTotal characters extracted:", len(text))

    print("\nExtracted text preview:\n")
    print(text[:2000])
