from otree.api import *

doc = 'Extreme weather event experience 3'

class C(BaseConstants):
    NAME_IN_URL = 'ewe3'
    PLAYERS_PER_GROUP = None
    NUM_ROUNDS = 1

class Subsession(BaseSubsession):
    pass

class Group(BaseGroup):
    pass

def make_q(label):
    return models.IntegerField(label=label, choices=[1, 2, 3, 4], widget=widgets.RadioSelect)

class Player(BasePlayer):
    q15 = make_q('Floods')
    q16 = make_q('Heat waves')
    q17 = make_q('Cold temperatures')
    q18 = make_q('Wildfires')
    q19 = make_q('Droughts')
    q20 = make_q('Severe winds or tornadoes')

# PAGES
class EWEthird(Page):
    form_model = 'player'
    form_fields = ['q15', 'q16', 'q17', 'q18', 'q19', 'q20']

class Outro(Page):
    form_model = 'player'

page_sequence = [EWEthird, Outro]