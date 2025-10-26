"""
Web Scraper Module
Scrapes table data from static websites
"""

import requests
from bs4 import BeautifulSoup
from typing import List, Dict, Optional
import json


class TableScraper:
    """Scrape table data from websites"""

    def __init__(self):
        self.headers = {
            'User-Agent': 'Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36'
        }

    def fetch_url(self, url: str) -> Optional[str]:
        """
        Fetch HTML content from URL

        Args:
            url: Website URL

        Returns:
            HTML content as string or None if failed
        """
        try:
            response = requests.get(url, headers=self.headers, timeout=10)
            response.raise_for_status()
            return response.text
        except requests.exceptions.RequestException as e:
            print(f"Error fetching URL: {str(e)}")
            return None

    def extract_tables(self, html: str) -> List[Dict]:
        """
        Extract all tables from HTML

        Args:
            html: HTML content

        Returns:
            List of tables, each table is a dict with headers and rows
        """
        soup = BeautifulSoup(html, 'html.parser')
        tables = soup.find_all('table')

        extracted_tables = []

        for idx, table in enumerate(tables):
            table_data = {
                'table_number': idx + 1,
                'headers': [],
                'rows': []
            }

            # Extract headers
            headers = table.find_all('th')
            if headers:
                table_data['headers'] = [header.get_text(strip=True) for header in headers]
            else:
                # If no <th> tags, try to use first row as headers
                first_row = table.find('tr')
                if first_row:
                    cells = first_row.find_all(['td', 'th'])
                    table_data['headers'] = [cell.get_text(strip=True) for cell in cells]

            # Extract rows
            rows = table.find_all('tr')
            for row in rows:
                cells = row.find_all('td')
                if cells:  # Skip header rows
                    row_data = [cell.get_text(strip=True) for cell in cells]
                    table_data['rows'].append(row_data)

            if table_data['rows']:  # Only add tables with data
                extracted_tables.append(table_data)

        return extracted_tables

    def scrape_url(self, url: str) -> Dict:
        """
        Scrape table data from a URL

        Args:
            url: Website URL

        Returns:
            Dictionary containing URL and extracted tables
        """
        print(f"Scraping URL: {url}")

        html = self.fetch_url(url)
        if not html:
            return {
                'url': url,
                'status': 'failed',
                'tables': []
            }

        tables = self.extract_tables(html)

        result = {
            'url': url,
            'status': 'success',
            'table_count': len(tables),
            'tables': tables
        }

        print(f"Found {len(tables)} table(s)")

        return result

    def format_as_json(self, scraped_data: Dict, pretty: bool = True) -> str:
        """
        Format scraped data as JSON

        Args:
            scraped_data: Dictionary containing scraped data
            pretty: Whether to pretty-print JSON

        Returns:
            JSON string
        """
        if pretty:
            return json.dumps(scraped_data, indent=2, ensure_ascii=False)
        return json.dumps(scraped_data, ensure_ascii=False)

    def tables_to_dict_list(self, tables: List[Dict]) -> List[List[Dict]]:
        """
        Convert tables to list of dictionaries (each row as dict)

        Args:
            tables: List of table dictionaries

        Returns:
            List of tables, where each table is a list of row dictionaries
        """
        result = []

        for table in tables:
            headers = table['headers']
            rows = table['rows']

            # Convert each row to a dictionary using headers as keys
            table_dicts = []
            for row in rows:
                if len(row) == len(headers):
                    row_dict = dict(zip(headers, row))
                    table_dicts.append(row_dict)
                else:
                    # Handle mismatched columns
                    row_dict = {}
                    for i, value in enumerate(row):
                        key = headers[i] if i < len(headers) else f"column_{i+1}"
                        row_dict[key] = value
                    table_dicts.append(row_dict)

            result.append(table_dicts)

        return result


def main():
    """Example usage"""
    scraper = TableScraper()

    # Example URL (you can replace with actual URL)
    test_url = "https://example.com"

    # Scrape the URL
    result = scraper.scrape_url(test_url)

    # Print as JSON
    print("\nScraped Data (JSON):")
    print(scraper.format_as_json(result))


if __name__ == "__main__":
    main()
