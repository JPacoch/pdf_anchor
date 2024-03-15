from PyPDF2 import PdfReader, PdfMerger

doc = PdfReader("input/inputpdf.pdf")

merger = PdfMerger()
merger.append(doc, import_bookmarks=True)
boomarks = merger.bookmarks
namedest = {}

for a in boomarks:
    if isinstance(a, list):
        for b in a:
            namedest.update({b.title.lower(): b.page})
    else:
        namedest.update({a.title.lower(): a.page})

for k,v in namedest.items():
    merger.add_named_destination(title=k, pagenum=v)


merger.write("output/test.pdf")