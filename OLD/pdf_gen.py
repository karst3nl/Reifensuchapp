from fpdf import FPDF


def generate_pdf():
    pdf = FPDF('P','mm','A4')
    pdf.add_page()
    pdf.set_font('helvetica','',16)

    pdf.cell(40,10, 'Hello World')
    pdf.output('testing.pdf')

generate_pdf()