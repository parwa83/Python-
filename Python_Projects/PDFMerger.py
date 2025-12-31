from PyPDF2 import PdfReader, PdfWriter

merger = PdfWriter()

n = int(input("How many PDFs you want to merge?\n"))
#You need to first add PDFs to be merged in Folder Python_Projects.

pdfs = []
for i in range(n):
    name = input("Enter the name of pdf: ")
    pdfs.append(name)

for pdf in pdfs:
    reader = PdfReader(pdf)
    for page in reader.pages:
        merger.add_page(page)

merger.write("Merged-pdf.pdf")
merger.close()

print("PDFs merged successfully!")
