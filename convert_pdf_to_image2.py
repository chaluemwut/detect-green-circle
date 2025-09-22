def covert_pdf_to_image(file_name):
    import os

    from pdf2image import convert_from_path

    pdf_path = f'pdf/{file_name}'
    output_dir = 'pdf_page_output'

    os.makedirs(output_dir, exist_ok=True)

    pages = convert_from_path(pdf_path, dpi=300)
    for i, page in enumerate(pages):
        out_path = os.path.join(output_dir, f'page_{i+1}.png')
        page.save(out_path, 'PNG')
        print(f'IMAGE PATH:  {out_path}')
    return len(pages)+1
