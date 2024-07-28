from flask_wtf import FlaskForm
from wtforms import StringField,TextAreaField,SubmitField


class radwechsel_eintrag(FlaskForm):
    
    lagerplatzeintrag = StringField('Lagerplatz')
    kennzeicheneintrag = StringField('Kennzeichen')
    nameeintrag = StringField('Name')
    autoeintrag = StringField('Auto')
    reifenarteintrag = StringField('Reifenart')
    profiltiefevaeintrag = StringField('Profiltiefe VA')
    profiltiefehaeintrag = StringField('Profiltiefe HA')
    reifengrößevaeintrag = StringField('Reifengröße VA')
    reifengrößehaeintrag = StringField('Reifengröße HA')

    submiteintrag = SubmitField('Eintragen und PDF erstellen')