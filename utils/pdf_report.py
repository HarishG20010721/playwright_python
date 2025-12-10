from fpdf import FPDF
from PIL import Image
import os
import textwrap

class PDFReport:
    def __init__(self, file_name="test_report.pdf"):
        self.pdf = FPDF()
        self.pdf.set_auto_page_break(auto=False)
        self.pdf.set_font("Arial", '', 12)
        self.file_name = file_name
        self.margin = 10
        self.page_width = 210  # A4 width in mm
        self.page_height = 297  # A4 height in mm
        self.current_y = self.margin
        self.step_block_height = 120  # Each step block height (text + image)
        self.pdf.add_page()

    def add_title(self, title):
        self.pdf.set_font("Arial", 'B', 16)
        self.pdf.set_y(self.margin)
        self.pdf.multi_cell(0, 10, title, align="C")
        self.pdf.set_font("Arial", '', 12)
        self.current_y = self.pdf.get_y() + 5

    def add_step(self, step_description, image_path, max_width=180, max_height=100):
        # Check if step fits on current page
        if self.current_y + self.step_block_height > self.page_height - self.margin:
            self.pdf.add_page()
            self.current_y = self.margin

        # Add step description
        lines = textwrap.wrap(step_description, width=90)
        self.pdf.set_xy(self.margin, self.current_y)
        for line in lines:
            self.pdf.multi_cell(0, 8, line)
            self.current_y += 8

        # Add image
        if os.path.exists(image_path):
            with Image.open(image_path) as img:
                img_width, img_height = img.size

            scale = min(max_width / img_width, max_height / img_height, 1)
            display_width = img_width * scale
            display_height = img_height * scale

            x = (self.page_width - display_width) / 2
            y = self.current_y + 2
            self.pdf.image(image_path, x=x, y=y, w=display_width, h=display_height)
            self.current_y += display_height + 10
        else:
            self.pdf.set_xy(self.margin, self.current_y)
            self.pdf.multi_cell(0, 8, f"Image not found: {image_path}")
            self.current_y += 10

    def save(self):
        self.pdf.output(self.file_name)
