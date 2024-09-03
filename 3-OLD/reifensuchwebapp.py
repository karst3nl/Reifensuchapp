from flask import Flask, render_template, url_for, request, redirect
import csv
from radwechsel_eintrag import radwechsel_eintrag
import time
from datetime import datetime
import pdfkit
import webbrowser
from fpdf import FPDF
import os


app = Flask(__name__)
app.config["SECRET_KEY"] = "sh4d0w"


def generate_pdf():
    pdf = FPDF('P','mm','A4')
    pdf.add_page()
    pdf.set_font('helvetica','',16)

    pdf.cell(40,10, 'Hello World')
    pdf.output('testing.pdf')
    



def search_csv_lagerplatz(lagerplatzquery):
    results_lagerplatz = []
    with open('data.csv', newline='') as csvfile:
        reader = csv.DictReader(csvfile)
        data = list(reader)
        reversed_data = reversed(data)
        for row in reversed_data:
            if lagerplatzquery in row['lagerplatz'].lower():
                results_lagerplatz.append(row)
    return results_lagerplatz

def search_csv_kennzeichen(kennzeichenquery):
    results_kennzeichen = []
    with open('data.csv', newline='') as csvfile:
        reader = csv.DictReader(csvfile)
        data = list(reader)
        reversed_data = reversed(data)
        for row in reversed_data:
            if kennzeichenquery.lower() in row['kennzeichen'].lower():
                results_kennzeichen.append(row)
    return results_kennzeichen

def search_csv_name(namequery):
    results_name = []
    with open('data.csv', newline='') as csvfile:
        reader = csv.DictReader(csvfile)
        data = list(reader)
        reversed_data = reversed(data)
        for row in reversed_data:
            if namequery.lower() == row['name'].lower():
                results_name.append(row)
    return results_name



def final_results():
    final_results = []
    return final_results





@app.route('/', methods=['POST','GET']) 
def home():
    return render_template('home.html')



@app.route('/pdf_viewer', methods=['POST','GET'])
def pdf_viewer():
    # Render the PDF viewer template with the filename
    return render_template('pdf_template.html')

@app.route('/radwechsel' , methods=['POST','GET'])
def radwechsel():
    form = radwechsel_eintrag()
    now_date = str(datetime.today().strftime('%d-%m-%Y %H:%M:%S'))
    tätigkeit = "Radwechsel"
    
    if form.validate_on_submit():
        
        with open ("data.csv", "a", newline="") as csvfile:
            writer = csv.writer(csvfile)
            writer.writerow([now_date,tätigkeit,form.data["lagerplatzeintrag"],form.data["kennzeicheneintrag"],form.data["nameeintrag"]])
        
        generate_pdf()
    return render_template('radwechsel.html',form=form)
    


@app.route('/neueinlagerung', methods=['POST','GET'])
def neueinlagerung():
   return render_template('neueinlagerung.html')

@app.route('/auslagerung',methods=['POST','GET'])
def auslagerung():
   return render_template('auslagerung.html')


@app.route('/search_lagerplatz',methods=['POST'])
def search_lagerplatz():
    lagerplatzquery = request.form['lagerplatz']
    results = search_csv_lagerplatz(lagerplatzquery)
    return render_template('homewithresults.html', final_results=results)


@app.route('/search_kennzeichen',methods=['POST'])
def search_kennzeichen():
    kennzeichenquerry = request.form['kennzeichen']
    results = search_csv_kennzeichen(kennzeichenquerry)
    return render_template('homewithresults.html', final_results=results)

@app.route('/search_name',methods=['POST'])
def search_name():
    namequery = request.form['name']
    results = search_csv_name(namequery)
    return render_template('homewithresults.html', final_results=results)


if __name__ == '__main__':
    app.run(host="192.168.178.116", debug=True)
