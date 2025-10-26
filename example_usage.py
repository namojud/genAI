"""
Example usage of QR Code Reader & Web Scraper

This script demonstrates how to use the different modules
"""

import os
from qr_reader import QRCodeReader
from web_scraper import TableScraper
from main import QRWebScraper


def example_1_qr_reader():
    """Example 1: Using QR Reader only"""
    print("\n" + "="*60)
    print("Example 1: QR Code Reader Only")
    print("="*60)

    reader = QRCodeReader()

    # Replace with your PDF path
    pdf_path = "sample.pdf"

    if not os.path.exists(pdf_path):
        print(f"PDF file not found: {pdf_path}")
        print("Please create a sample PDF with QR codes to test")
        return

    # Read QR codes
    qr_codes = reader.read_pdf(pdf_path)

    print(f"\nFound {len(qr_codes)} QR code(s):")
    for qr in qr_codes:
        print(f"  Page {qr['page']}: {qr['data']}")

    # Extract URLs
    urls = reader.extract_urls(qr_codes)
    print(f"\nExtracted URLs:")
    for url in urls:
        print(f"  - {url}")


def example_2_web_scraper():
    """Example 2: Using Web Scraper only"""
    print("\n" + "="*60)
    print("Example 2: Web Scraper Only")
    print("="*60)

    scraper = TableScraper()

    # Example URL with tables - Wikipedia example
    test_url = "https://en.wikipedia.org/wiki/List_of_countries_by_population_(United_Nations)"

    print(f"\nScraping URL: {test_url}")

    # Scrape the website
    result = scraper.scrape_url(test_url)

    print(f"\nStatus: {result['status']}")
    print(f"Tables found: {result['table_count']}")

    # Display first table summary
    if result['tables']:
        first_table = result['tables'][0]
        print(f"\nFirst table:")
        print(f"  Headers: {first_table['headers']}")
        print(f"  Number of rows: {len(first_table['rows'])}")
        print(f"\n  Sample rows (first 3):")
        for i, row in enumerate(first_table['rows'][:3], 1):
            print(f"    Row {i}: {row}")

    # Get as JSON
    json_output = scraper.format_as_json(result)
    print(f"\nJSON output (first 500 chars):")
    print(json_output[:500] + "...")


def example_3_full_workflow():
    """Example 3: Full workflow - PDF to Web Scraping"""
    print("\n" + "="*60)
    print("Example 3: Full Workflow")
    print("="*60)

    scraper = QRWebScraper()

    # Replace with your PDF path
    pdf_path = "sample.pdf"

    if not os.path.exists(pdf_path):
        print(f"\nPDF file not found: {pdf_path}")
        print("Please create a sample PDF with QR codes to test")
        print("\nTo create a test PDF with QR code:")
        print("1. Generate a QR code pointing to a website with tables")
        print("2. Insert it into a PDF document")
        print("3. Save as 'sample.pdf' in this directory")
        return

    # Process PDF and save results
    output_path = "output.json"
    result = scraper.process_pdf(pdf_path, output_path)

    # Print formatted output
    print(scraper.format_output(result))


def example_4_create_test_qr():
    """Example 4: Create a test QR code (requires qrcode library)"""
    print("\n" + "="*60)
    print("Example 4: Generate Test QR Code")
    print("="*60)

    try:
        import qrcode
        from PIL import Image

        # Create QR code with a URL that has tables
        test_url = "https://en.wikipedia.org/wiki/List_of_countries_by_population_(United_Nations)"

        qr = qrcode.QRCode(
            version=1,
            error_correction=qrcode.constants.ERROR_CORRECT_L,
            box_size=10,
            border=4,
        )
        qr.add_data(test_url)
        qr.make(fit=True)

        img = qr.make_image(fill_color="black", back_color="white")
        img.save("test_qr_code.png")

        print(f"\nQR code created: test_qr_code.png")
        print(f"URL encoded: {test_url}")
        print("\nNow you can:")
        print("1. Insert this QR code into a PDF document")
        print("2. Save as 'sample.pdf'")
        print("3. Run the full workflow example")

    except ImportError:
        print("\nqrcode library not installed")
        print("Install it with: pip install qrcode[pil]")
        print("\nAlternatively, create a QR code online at:")
        print("https://www.qr-code-generator.com/")


def main():
    """Run examples"""
    print("\n" + "="*60)
    print("QR Code Reader & Web Scraper - Examples")
    print("="*60)

    print("\nAvailable examples:")
    print("1. QR Code Reader only")
    print("2. Web Scraper only")
    print("3. Full workflow (PDF → QR → Web)")
    print("4. Generate test QR code")

    choice = input("\nSelect example (1-4) or 'all' to run all: ").strip()

    if choice == '1':
        example_1_qr_reader()
    elif choice == '2':
        example_2_web_scraper()
    elif choice == '3':
        example_3_full_workflow()
    elif choice == '4':
        example_4_create_test_qr()
    elif choice.lower() == 'all':
        example_1_qr_reader()
        example_2_web_scraper()
        example_3_full_workflow()
        example_4_create_test_qr()
    else:
        print("Invalid choice")

    print("\n" + "="*60)
    print("Examples complete!")
    print("="*60 + "\n")


if __name__ == "__main__":
    main()
