
import re

from pdf_loader import extract_text_from_pdf, PDF_PATH


def split_into_chunks(text, chunk_size=700, overlap=100):

    # Step 1: Split text using single or multiple newlines
    paragraphs = [
        p.strip()
        for p in re.split(r"\n+", text)
        if p.strip()
    ]

    chunks = []
    current_chunk = ""

    # Step 2: Combine paragraphs within the target size
    for paragraph in paragraphs:

        if len(paragraph) > chunk_size:
            if current_chunk:
                chunks.append(current_chunk)
                current_chunk = ""

            # Split unusually long paragraphs
            for start in range(0, len(paragraph), chunk_size - overlap):
                piece = paragraph[start:start + chunk_size]
                chunks.append(piece)

        elif not current_chunk:
            current_chunk = paragraph

        elif len(current_chunk) + len(paragraph) + 2 <= chunk_size:
            current_chunk += "\n" + paragraph

        else:
            chunks.append(current_chunk)

            # Keep some previous context as overlap
            current_chunk = current_chunk[-overlap:] + "\n" + paragraph

    if current_chunk:
        chunks.append(current_chunk)

    return chunks


if __name__ == "__main__":

    text = extract_text_from_pdf(PDF_PATH)
    chunks = split_into_chunks(text)

    print("\nTotal chunks:", len(chunks))

    for i, chunk in enumerate(chunks):
        print(f"\n========== CHUNK {i} ==========")
        print("Characters:", len(chunk))
        print(chunk)
