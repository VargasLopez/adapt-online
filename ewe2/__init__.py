from otree.api import *

doc = 'Extreme weather event experience 2'

class C(BaseConstants):
    NAME_IN_URL = 'ewe2'
    PLAYERS_PER_GROUP = None
    NUM_ROUNDS = 1

class Subsession(BaseSubsession):
    pass

class Group(BaseGroup):
    pass

def make_q(label):
    return models.IntegerField(label=label, choices=[1, 2, 3, 4, 5], widget=widgets.RadioSelect)

class Player(BasePlayer):
    q7 = make_q('Heavy rain')
    q8 = make_q('Floods')
    q9 = make_q('Tornadoes')
    q10 = make_q('Droughts')
    q11 = make_q('Heat waves')
    q12 = make_q('Cold temperatures')
    q13 = make_q('Severe winds')
    q14 = make_q('Wildfires')

# PAGES
class EWEsecond(Page):
    form_model = 'player'
    form_fields = ['q7', 'q8', 'q9', 'q10', 'q11', 'q12', 'q13', 'q14']

page_sequence = [EWEsecond]