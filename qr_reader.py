"""
QR Code Reader Module
Reads QR codes from PDF documents and extracts URLs
"""

import fitz  # PyMuPDF
import cv2
import numpy as np
from pyzbar.pyzbar import decode
from PIL import Image
import io
from typing import List, Dict, Optional


class QRCodeReader:
    """Extract QR codes from PDF documents"""

    def __init__(self):
        self.qr_codes = []

    def read_pdf(self, pdf_path: str) -> List[Dict[str, any]]:
        """
        Read QR codes from a PDF file

        Args:
            pdf_path: Path to the PDF file

        Returns:
            List of dictionaries containing QR code data and page numbers
        """
        qr_codes = []

        try:
            # Open the PDF
            pdf_document = fitz.open(pdf_path)

            # Process each page
            for page_num in range(len(pdf_document)):
                page = pdf_document[page_num]

                # Convert page to image
                pix = page.get_pixmap(matrix=fitz.Matrix(2, 2))  # 2x zoom for better quality
                img_data = pix.tobytes("png")

                # Convert to PIL Image
                image = Image.open(io.BytesIO(img_data))

                # Convert to numpy array for OpenCV
                img_array = np.array(image)

                # Detect QR codes
                decoded_objects = decode(img_array)

                # Extract QR code data
                for obj in decoded_objects:
                    qr_data = {
                        'page': page_num + 1,
                        'type': obj.type,
                        'data': obj.data.decode('utf-8'),
                        'rect': obj.rect
                    }
                    qr_codes.append(qr_data)
                    print(f"Found QR code on page {page_num + 1}: {qr_data['data']}")

            pdf_document.close()

            if not qr_codes:
                print("No QR codes found in the PDF")

            return qr_codes

        except Exception as e:
            print(f"Error reading PDF: {str(e)}")
            raise

    def extract_urls(self, qr_codes: List[Dict]) -> List[str]:
        """
        Extract URLs from QR code data

        Args:
            qr_codes: List of QR code dictionaries

        Returns:
            List of URLs found in QR codes
        """
        urls = []
        for qr in qr_codes:
            data = qr['data']
            # Check if data is a URL
            if data.startswith('http://') or data.startswith('https://'):
                urls.append(data)
            else:
                # Some QR codes might contain URL without protocol
                print(f"Warning: QR code data may not be a URL: {data}")
                urls.append(data)

        return urls


def main():
    """Example usage"""
    reader = QRCodeReader()

    # Example: Read QR codes from a PDF
    pdf_path = "sample.pdf"
    qr_codes = reader.read_pdf(pdf_path)

    print(f"\nFound {len(qr_codes)} QR code(s)")

    # Extract URLs
    urls = reader.extract_urls(qr_codes)
    print(f"\nExtracted URLs:")
    for url in urls:
        print(f"  - {url}")


if __name__ == "__main__":
    main()
