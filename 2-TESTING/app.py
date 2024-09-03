from flask import Flask, app, json, redirect, render_template, request, session, url_for, jsonify, flash
import csv
import os
from datetime import datetime



app = Flask(__name__)


@app.route('/',methods=['POST','GET'])
def index():
 
 return render_template('startseite.html') 

@app.route('/suchanfrage',methods=['POST','GET'])
def suchanfrage():
    ## input aus Form in variable  
    suchanfrage = request.form.get("suche").upper()
    results_lagerplatz = []
    with open('data.csv', newline='') as csvfile:
        reader = csv.DictReader(csvfile)
        data = list(reader)
        reversed_data = list(reversed(data))
        for row in reversed_data:
            if suchanfrage == row['NAME']:
                results_lagerplatz.append(row)
            elif suchanfrage in row['KENNZEICHEN']:
               results_lagerplatz.append(row)
            elif suchanfrage == row['LAGERPLATZ']:
               results_lagerplatz.append(row)
    
    ergebnisse = results_lagerplatz

         
    return render_template('startseite_ergebnisse.html',suchergebnisse=ergebnisse)

@app.route('/freieplätze',methods=['POST','GET'])
def freieplätze():
    freie_plätze = []
    with open('frei.csv', newline='') as csvfile:
        reader = csv.DictReader(csvfile)
        data = list(reader)
        reversed_data = list(reversed(data))
        for row in reversed_data:
            freie_plätze.append(row)
    
    ergebnisse = freie_plätze


    return render_template('startseite_freie.html',freie=ergebnisse) 

@app.route('/radwechseleintrag_seite',methods=['POST','GET'])
def radwechseleintrag_seite():
 return render_template('radwechseleintrag.html') 

@app.route('/auslagerungeintrag_seite',methods=['POST','GET'])
def auslagerungeintrag_seite():
 return render_template('auslagerungeintrag.html') 

@app.route('/neueinlagerungeintrag_seite',methods=['POST','GET'])
def neueinlagerungeintrag_seite():
    return render_template('neueinlagerungeintrag.html') 

@app.route('/reservierungeintrag_seite',methods=['POST','GET'])
def reservierungeintrag_seite():
 return render_template('reservierungeintrag.html') 

## radwechseleintrag.html leitet hier hin wenn Form ist ausgefüllt und Submit Button ist geklickt
@app.route('/radwechseleintrag_submit_seite',methods=['POST','GET']) 
def radwechseleintrag_submit_seite():

    ##aktuelles Datum der eingabe als Variable speichern
    now_date = str(datetime.today().strftime('%d.%m.%Y %H:%M:%S'))
    date_for_pdf = str(datetime.today().strftime('%d.%m.%Y'))

    ## Tätigkeit ist festgelgt nach App Route 
    tätigkeit = "Radwechsel"

    ## input aus Form in variable  
    name = request.form.get("name_input").upper()
    kennzeichen = request.form.get("kennzeichen_input").upper()
    lager = request.form.get("lager_input")
    lagernummer = request.form.get("lagernummer_input")
    automarke = request.form.get("automarke_input")
    automodell = request.form.get("automodell_input")
    reifenart = request.form.get("reifenart_input")
    felgenart = request.form.get("felgenart_input")
    profiltiefevorne = request.form.get("profiltiefe_vorne_input")
    profiltiefehinten = request.form.get("profiltiefe_hinten_input")
    radschrauben = request.form.get("radschrauben_input")
    felgenschloss = request.form.get("felgenschloss_input")
    hinweise = request.form.get("hinweise_input")
    radkappen = request.form.get("radkappen_input")

    ##lager und lagernummer werden zusammengeführt in eine Variable
    lagerplatz = lager + "." + lagernummer

    ##automarke und automodell werden zusammengeführt in eine Variable
    auto = automarke + " " + automodell

    ## variable aus Form in Liste und Liste als Variable um in CSV Datei einzutragen
    csv_input = [now_date,tätigkeit,name,kennzeichen,lagerplatz,auto,reifenart,felgenart,profiltiefevorne,profiltiefehinten,radschrauben,felgenschloss,radkappen,hinweise]
    
    ## CSV Datei wird geöffnet und neue Zeile wird geschrieben
    with open ("data.csv", mode="a", newline="") as csvfile:
        writer = csv.writer(csvfile)
        writer.writerow(csv_input)


    return  render_template('eintrag-zum-drucken-rw-neu.html',datumforpdf=date_for_pdf,
                            nameforpdf=name,
                            kennzeichenforpdf=kennzeichen,
                            lagerplatzforpdf=lagerplatz,
                            autoforpdf=auto,
                            reifenartforpdf=reifenart,
                            felgenartforpdf=felgenart,
                            profiltiefevorneforpdf=profiltiefevorne,    
                            profiltiefehintenforpdf=profiltiefehinten,
                            radschraubenforpdf=radschrauben,
                            felgenschlossforpdf=felgenschloss,
                            radkappenforpdf=radkappen,
                            hinweiseforpdf=hinweise)


@app.route('/neueinlagerungeintrag_submit_seite',methods=['POST','GET']) 
def neueinlagerungeintrag_submit_seite():

    ##aktuelles Datum der eingabe als Variable speichern
    now_date = str(datetime.today().strftime('%d.%m.%Y %H:%M:%S'))
    date_for_pdf = str(datetime.today().strftime('%d.%m.%Y'))

    ## Tätigkeit ist festgelgt nach App Route 
    tätigkeit = "Neueinlagerung"

    ## input aus Form in variable  
    name = request.form.get("name_input").upper()
    kennzeichen = request.form.get("kennzeichen_input").upper()
    lager = request.form.get("lager_input")
    lagernummer = request.form.get("lagernummer_input")
    automarke = request.form.get("automarke_input")
    automodell = request.form.get("automodell_input")
    reifenart = request.form.get("reifenart_input")
    felgenart = request.form.get("felgenart_input")
    profiltiefevorne = request.form.get("profiltiefe_vorne_input")
    profiltiefehinten = request.form.get("profiltiefe_hinten_input")
    radschrauben = request.form.get("radschrauben_input")
    radkappen = request.form.get("radkappen_input")
    felgenschloss = request.form.get("felgenschloss_input")
    hinweise = request.form.get("hinweise_input")

    ##lager und lagernummer werden zusammengeführt in eine Variable
    lagerplatz = lager + "." + lagernummer

    ##automarke und automodell werden zusammengeführt in eine Variable
    auto = automarke + " " + automodell

    ## variable aus Form in Liste und Liste als Variable um in CSV Datei einzutragen
    csv_input = [now_date,tätigkeit,name,kennzeichen,lagerplatz,auto,reifenart,felgenart,profiltiefevorne,profiltiefehinten,radschrauben,felgenschloss,radkappen,hinweise]
    
    ## CSV Datei wird geöffnet und neue Zeile wird geschrieben
    with open ("data.csv", mode="a", newline="") as csvfile:
        writer = csv.writer(csvfile)
        writer.writerow(csv_input)


    return  render_template('eintrag-zum-drucken-rw-neu.html',datumforpdf=date_for_pdf,
                            nameforpdf=name,
                            kennzeichenforpdf=kennzeichen,
                            lagerplatzforpdf=lagerplatz,
                            autoforpdf=auto,
                            reifenartforpdf=reifenart,
                            felgenartforpdf=felgenart,
                            profiltiefevorneforpdf=profiltiefevorne,
                            profiltiefehintenforpdf=profiltiefehinten,
                            radschraubenforpdf=radschrauben,
                            felgenschlossforpdf=felgenschloss,
                            radkappenforpdf=radkappen,
                            hinweiseforpdf=hinweise)

@app.route('/auslagerungeintrag_submit_seite',methods=['POST','GET']) 
def auslagerungeintrag_submit_seite():

    ##aktuelles Datum der eingabe als Variable speichern
    now_date = str(datetime.today().strftime('%d.%m.%Y %H:%M:%S'))
    date_for_pdf = str(datetime.today().strftime('%d.%m.%Y'))

    ## Tätigkeit ist festgelgt nach App Route 
    tätigkeit = "Auslagerung"

    ## input aus Form in variable  
    name = request.form.get("name_input").upper()
    kennzeichen = request.form.get("kennzeichen_input").upper()
    lager = request.form.get("lager_input")
    lagernummer = request.form.get("lagernummer_input")
    automarke = request.form.get("automarke_input")
    automodell = request.form.get("automodell_input")

    ##automarke und automodell werden zusammengeführt in eine Variable
    auto = automarke + " " + automodell
    ##lager und lagernummer werden zusammengeführt in eine Variable
    lagerplatz = lager + "." + lagernummer

    ## variable aus Form in Liste und Liste als Variable um in CSV Datei einzutragen
    csv_input = [now_date,tätigkeit,name,kennzeichen,lagerplatz,auto]
    
    ## CSV Datei wird geöffnet und neue Zeile wird geschrieben
    with open ("data.csv", mode="a", newline="") as csvfile:
        writer = csv.writer(csvfile)
        writer.writerow(csv_input)


    return  render_template('eintrag-zum-drucken-aus.html',datumforpdf=date_for_pdf,
                            nameforpdf=name,
                            kennzeichenforpdf=kennzeichen,
                            lagerplatzforpdf=lagerplatz,
                            autoforpdf=auto
                            )

@app.route('/reservierungeintrag_submit_seite',methods=['POST','GET']) 
def reservierungeintrag_submit_seite():

    ##aktuelles Datum der eingabe als Variable speichern
    now_date = str(datetime.today().strftime('%d.%m.%Y %H:%M:%S'))
    date_for_pdf = str(datetime.today().strftime('%d.%m.%Y'))

    ## Tätigkeit ist festgelgt nach App Route 
    tätigkeit = "Reservierung"

    ## input aus Form in variable  
    name = request.form.get("name_input").upper()
    kennzeichen = request.form.get("kennzeichen_input").upper()
    lager = request.form.get("lager_input")
    lagernummer = request.form.get("lagernummer_input")
    

    
    ##lager und lagernummer werden zusammengeführt in eine Variable
    lagerplatz = lager + "." + lagernummer

    ## variable aus Form in Liste und Liste als Variable um in CSV Datei einzutragen
    csv_input = [now_date,tätigkeit,name,kennzeichen,lagerplatz,]
    
    ## CSV Datei wird geöffnet und neue Zeile wird geschrieben
    with open ("data.csv", mode="a", newline="") as csvfile:
        writer = csv.writer(csvfile)
        writer.writerow(csv_input)


    return  render_template('eintrag-zum-drucken-aus.html',datumforpdf=date_for_pdf,
                            nameforpdf=name,
                            kennzeichenforpdf=kennzeichen,
                            lagerplatzforpdf=lagerplatz,
                            
                            )




if __name__ == '__main__':
    app.run(host="127.0.0.1", debug=True)