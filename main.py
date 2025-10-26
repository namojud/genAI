"""
Main Module
Orchestrates QR code reading and web scraping workflow
"""

import json
import os
from typing import Dict, List, Optional
from qr_reader import QRCodeReader
from web_scraper import TableScraper


class QRWebScraper:
    """Main class to orchestrate QR code reading and web scraping"""

    def __init__(self):
        self.qr_reader = QRCodeReader()
        self.web_scraper = TableScraper()

    def process_pdf(self, pdf_path: str, output_path: Optional[str] = None) -> Dict:
        """
        Process a PDF document: read QR codes and scrape linked websites

        Args:
            pdf_path: Path to PDF file
            output_path: Optional path to save JSON output

        Returns:
            Dictionary containing all extracted data
        """
        print(f"\n{'='*60}")
        print(f"Processing PDF: {pdf_path}")
        print(f"{'='*60}\n")

        # Step 1: Read QR codes from PDF
        print("Step 1: Reading QR codes from PDF...")
        try:
            qr_codes = self.qr_reader.read_pdf(pdf_path)
        except Exception as e:
            return {
                'status': 'error',
                'error': f"Failed to read PDF: {str(e)}",
                'pdf_path': pdf_path
            }

        if not qr_codes:
            return {
                'status': 'error',
                'error': 'No QR codes found in PDF',
                'pdf_path': pdf_path,
                'qr_codes': []
            }

        print(f"Found {len(qr_codes)} QR code(s)\n")

        # Step 2: Extract URLs
        print("Step 2: Extracting URLs from QR codes...")
        urls = self.qr_reader.extract_urls(qr_codes)
        print(f"Extracted {len(urls)} URL(s)\n")

        # Step 3: Scrape each URL
        print("Step 3: Scraping websites for table data...")
        scraped_data = []

        for url in urls:
            result = self.web_scraper.scrape_url(url)
            scraped_data.append(result)
            print()

        # Step 4: Compile results
        final_result = {
            'status': 'success',
            'pdf_path': pdf_path,
            'qr_codes_found': len(qr_codes),
            'qr_codes': qr_codes,
            'urls_extracted': len(urls),
            'websites_scraped': scraped_data
        }

        # Step 5: Save to file if output path provided
        if output_path:
            self.save_json(final_result, output_path)

        print(f"\n{'='*60}")
        print("Processing Complete!")
        print(f"{'='*60}\n")

        return final_result

    def save_json(self, data: Dict, output_path: str):
        """
        Save data to JSON file

        Args:
            data: Dictionary to save
            output_path: Path to output file
        """
        try:
            with open(output_path, 'w', encoding='utf-8') as f:
                json.dump(data, f, indent=2, ensure_ascii=False)
            print(f"Results saved to: {output_path}")
        except Exception as e:
            print(f"Error saving JSON: {str(e)}")

    def load_json(self, file_path: str) -> Optional[Dict]:
        """
        Load data from JSON file

        Args:
            file_path: Path to JSON file

        Returns:
            Dictionary or None if failed
        """
        try:
            with open(file_path, 'r', encoding='utf-8') as f:
                return json.load(f)
        except Exception as e:
            print(f"Error loading JSON: {str(e)}")
            return None

    def format_output(self, result: Dict) -> str:
        """
        Format result as human-readable string

        Args:
            result: Result dictionary

        Returns:
            Formatted string
        """
        if result['status'] == 'error':
            return f"Error: {result['error']}"

        output = []
        output.append(f"\nPDF: {result['pdf_path']}")
        output.append(f"QR Codes Found: {result['qr_codes_found']}")
        output.append(f"URLs Extracted: {result['urls_extracted']}")
        output.append("\n" + "="*60)

        for idx, website in enumerate(result['websites_scraped'], 1):
            output.append(f"\nWebsite {idx}: {website['url']}")
            output.append(f"Status: {website['status']}")
            output.append(f"Tables Found: {website['table_count']}")

            for table in website['tables']:
                output.append(f"\n  Table {table['table_number']}:")
                output.append(f"    Headers: {', '.join(table['headers'])}")
                output.append(f"    Rows: {len(table['rows'])}")

                # Show first few rows as sample
                for i, row in enumerate(table['rows'][:3]):
                    output.append(f"    Row {i+1}: {row}")

                if len(table['rows']) > 3:
                    output.append(f"    ... and {len(table['rows']) - 3} more rows")

        return "\n".join(output)


def main():
    """Example usage"""
    scraper = QRWebScraper()

    # Example: Process a PDF file
    pdf_path = "sample.pdf"

    if not os.path.exists(pdf_path):
        print(f"Error: PDF file not found: {pdf_path}")
        print("Please provide a valid PDF file with QR codes")
        return

    # Process the PDF and save results
    output_path = "output.json"
    result = scraper.process_pdf(pdf_path, output_path)

    # Print formatted output
    print(scraper.format_output(result))


if __name__ == "__main__":
    main()
