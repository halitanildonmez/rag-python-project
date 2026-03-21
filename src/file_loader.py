import pymupdf

class FileLoader:
    def __init__(self, path, output_path):
        self.path = path
        self.output_path = output_path

    def pdf_to_text(self):
        doc = pymupdf.open(self.path)
        out = open(self.output_path, "wb")
        for page in doc:
            text = page.get_text().encode("utf8")
            out.write(text)
            out.write(bytes((12,)))
        out.close()

    def read_text(self):
        with open(self.output_path) as f:
            text_output = f.read()
        return text_output