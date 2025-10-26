"""
Gradio Web UI for QR Code Reader and Web Scraper
"""

import gradio as gr
import json
import os
import tempfile
from main import QRWebScraper


class QRWebScraperUI:
    """Gradio UI for QR code reading and web scraping"""

    def __init__(self):
        self.scraper = QRWebScraper()

    def process_pdf_file(self, pdf_file):
        """
        Process uploaded PDF file

        Args:
            pdf_file: Gradio file upload object

        Returns:
            Tuple of (formatted_text, json_output, json_file_path)
        """
        if pdf_file is None:
            return "Please upload a PDF file", "", None

        try:
            # Get the file path
            pdf_path = pdf_file.name

            # Process the PDF
            result = self.scraper.process_pdf(pdf_path)

            # Format as readable text
            formatted_text = self.scraper.format_output(result)

            # Format as JSON
            json_output = json.dumps(result, indent=2, ensure_ascii=False)

            # Save JSON to temporary file for download
            with tempfile.NamedTemporaryFile(mode='w', delete=False, suffix='.json', encoding='utf-8') as f:
                json.dump(result, f, indent=2, ensure_ascii=False)
                json_file_path = f.name

            return formatted_text, json_output, json_file_path

        except Exception as e:
            error_msg = f"Error processing PDF: {str(e)}"
            return error_msg, "", None

    def create_interface(self):
        """Create and configure Gradio interface"""

        with gr.Blocks(title="QR Code Reader & Web Scraper", theme=gr.themes.Soft()) as interface:
            gr.Markdown(
                """
                # QR Code Reader & Web Scraper
                Upload a PDF document containing QR codes. The app will:
                1. Extract QR codes from the PDF
                2. Extract URLs from the QR codes
                3. Scrape table data from the websites
                4. Display results in JSON format
                """
            )

            with gr.Row():
                with gr.Column(scale=1):
                    pdf_input = gr.File(
                        label="Upload PDF Document",
                        file_types=[".pdf"],
                        type="filepath"
                    )

                    process_btn = gr.Button("Process PDF", variant="primary", size="lg")

                    gr.Markdown("### Instructions:")
                    gr.Markdown(
                        """
                        1. Upload a PDF containing QR codes
                        2. Click 'Process PDF'
                        3. View results in the Summary and JSON tabs
                        4. Download the JSON file if needed
                        """
                    )

                with gr.Column(scale=2):
                    with gr.Tabs():
                        with gr.Tab("Summary"):
                            summary_output = gr.Textbox(
                                label="Processing Summary",
                                lines=20,
                                max_lines=30,
                                show_copy_button=True
                            )

                        with gr.Tab("JSON Output"):
                            json_output = gr.Code(
                                label="Full JSON Output",
                                language="json",
                                lines=20
                            )

                        with gr.Tab("Download"):
                            json_file = gr.File(
                                label="Download JSON Results",
                                interactive=False
                            )

            # Connect the button to the processing function
            process_btn.click(
                fn=self.process_pdf_file,
                inputs=[pdf_input],
                outputs=[summary_output, json_output, json_file]
            )

            # Add examples section
            gr.Markdown("---")
            gr.Markdown(
                """
                ### About
                This tool extracts QR codes from PDF documents and scrapes table data from the linked websites.

                **Features:**
                - Supports multi-page PDFs
                - Extracts multiple QR codes per page
                - Scrapes all tables from websites
                - Exports data in JSON format

                **Supported:**
                - PDF documents with QR codes
                - Static websites (HTML tables)
                - HTTP and HTTPS URLs
                """
            )

        return interface

    def launch(self, **kwargs):
        """Launch the Gradio interface"""
        interface = self.create_interface()
        interface.launch(**kwargs)


def main():
    """Launch the Gradio app"""
    app = QRWebScraperUI()

    # Launch with sharing enabled (optional)
    # Set share=False for local use only
    app.launch(
        server_name="0.0.0.0",  # Allow external connections
        server_port=7860,
        share=False,  # Set to True to create a public link
        show_error=True
    )


if __name__ == "__main__":
    main()
