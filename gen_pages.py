import fitz, os, json

folder = r'e:\git\mostafa-portofolio\projects'
out = r'e:\git\mostafa-portofolio\screenshots'

mapping = {
    'Full Culvart.pdf': 'culvert',
    'Full High rise.pdf': 'highrise',
    'Full mosque.pdf': 'mosque',
    'Full Regulator.pdf': 'regulator',
    'Full Villa.pdf': 'villa',
    'Full weir.pdf': 'weir',
}

gallery = {}

for filename, name in mapping.items():
    filepath = os.path.join(folder, filename)
    doc = fitz.open(filepath)
    pages = []
    for i, page in enumerate(doc):
        out_path = os.path.join(out, f'{name}_page{i+1}.png')
        # Use 1.5x zoom for good quality but not too large
        pix = page.get_pixmap(matrix=fitz.Matrix(1.5, 1.5))
        pix.save(out_path)
        pages.append(f'screenshots/{name}_page{i+1}.png')
        print(f'  Generated: {name}_page{i+1}.png')
    gallery[name] = pages
    doc.close()
    print(f'Done: {name} ({len(pages)} pages)')

print('\nGallery data:')
print(json.dumps(gallery, indent=2))
