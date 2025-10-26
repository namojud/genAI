# QR Code Reader & Web Scraper

A Python application that reads QR codes from PDF documents and scrapes table data from the linked websites.

## Features

- Extract QR codes from PDF documents (single or multi-page)
- Support for multiple QR codes per page
- Extract URLs from QR codes
- Scrape table data from static websites
- Export data in JSON format
- Web UI for easy testing (Gradio)
- Command-line interface

## Requirements

- Python 3.11+
- Required libraries (see `requirements.txt` or `environment.yml`)

### System Dependencies

For Linux/Ubuntu:
```bash
sudo apt-get update
sudo apt-get install -y libzbar0 libzbar-dev
```

For macOS:
```bash
brew install zbar
```

For Windows:
- Download and install zbar from: https://sourceforge.net/projects/zbar/

## Installation

### Option 1: Using Conda (Recommended)

```bash
# Create environment from yml file
conda env create -f environment.yml

# Activate environment
conda activate llms
```

### Option 2: Using pip

```bash
# Create virtual environment
python -m venv venv

# Activate virtual environment
# On Linux/Mac:
source venv/bin/activate
# On Windows:
venv\Scripts\activate

# Install dependencies
pip install -r requirements.txt
```

## Usage

### 1. Web UI (Gradio)

Launch the web interface:

```bash
python app.py
```

Then open your browser to `http://localhost:7860`

Steps:
1. Upload a PDF document containing QR codes
2. Click "Process PDF"
3. View results in the Summary and JSON tabs
4. Download the JSON file if needed

### 2. Command Line

```python
from main import QRWebScraper

# Initialize scraper
scraper = QRWebScraper()

# Process a PDF and save results
result = scraper.process_pdf('sample.pdf', 'output.json')

# Print formatted output
print(scraper.format_output(result))
```

### 3. Module Usage

#### QR Code Reader Only

```python
from qr_reader import QRCodeReader

reader = QRCodeReader()
qr_codes = reader.read_pdf('document.pdf')
urls = reader.extract_urls(qr_codes)

print(f"Found URLs: {urls}")
```

#### Web Scraper Only

```python
from web_scraper import TableScraper

scraper = TableScraper()
result = scraper.scrape_url('https://example.com')

# Get as JSON
json_output = scraper.format_as_json(result)
print(json_output)
```

## Output Format

The application outputs JSON with the following structure:

```json
{
  "status": "success",
  "pdf_path": "sample.pdf",
  "qr_codes_found": 2,
  "qr_codes": [
    {
      "page": 1,
      "type": "QRCODE",
      "data": "https://example.com/data",
      "rect": {...}
    }
  ],
  "urls_extracted": 2,
  "websites_scraped": [
    {
      "url": "https://example.com/data",
      "status": "success",
      "table_count": 1,
      "tables": [
        {
          "table_number": 1,
          "headers": ["Name", "Value", "Status"],
          "rows": [
            ["Item 1", "100", "Active"],
            ["Item 2", "200", "Pending"]
          ]
        }
      ]
    }
  ]
}
```

## Project Structure

```
genAI/
├── qr_reader.py        # QR code extraction module
├── web_scraper.py      # Web scraping module
├── main.py             # Main orchestration logic
├── app.py              # Gradio web UI
├── requirements.txt    # Python dependencies
├── environment.yml     # Conda environment file
└── README.md          # This file
```

## How It Works

1. **QR Code Detection**: Uses PyMuPDF to convert PDF pages to images, then pyzbar to detect and decode QR codes
2. **URL Extraction**: Extracts URLs from QR code data
3. **Web Scraping**: Uses requests and BeautifulSoup to fetch and parse HTML tables
4. **Data Export**: Converts extracted data to JSON format

## Troubleshooting

### "No module named 'pyzbar'"
- Make sure zbar system library is installed (see System Dependencies)
- Reinstall pyzbar: `pip install pyzbar --force-reinstall`

### "No QR codes found"
- Ensure the PDF contains visible QR codes
- Try increasing the zoom factor in `qr_reader.py` (line 37)

### "Error fetching URL"
- Check internet connection
- Verify the URL is accessible
- Some websites may block automated requests

## Limitations

- Works best with static websites (JavaScript-heavy sites may not work)
- Requires stable internet connection for web scraping
- QR code quality affects detection rate

## Future Enhancements

- Support for dynamic websites (using Selenium/Playwright)
- OCR for text extraction
- Support for barcodes in addition to QR codes
- Batch processing multiple PDFs
- Database storage option
- API endpoint

## License

MIT License

## Contributing

Contributions are welcome! Please feel free to submit issues or pull requests.
