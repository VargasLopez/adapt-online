from otree.api import *

doc = 'Part 1: Extreme weather event experience 1'

class C(BaseConstants):
    NAME_IN_URL = 'ewe1'
    PLAYERS_PER_GROUP = None
    NUM_ROUNDS = 1

class Subsession(BaseSubsession):
    pass

class Group(BaseGroup):
    pass

def make_q(label):
    return models.IntegerField(label=label, choices=[1, 2, 3, 4], widget=widgets.RadioSelect, blank=False)

class Player(BasePlayer):
    q1 = make_q('Floods (causing property damage)')
    q2 = make_q('Health impacts from heat waves (dehydration, heat stroke, etc.)')
    q3 = make_q('Health impacts from cold temperatures (frost bite, etc.)')
    q4 = make_q('Severe winds (causing property damage or injuries)')
    q5 = make_q('Droughts')
    q6 = make_q('Wildfires')

# PAGES
class Intro(Page):
    form_model = 'player'

class EWEfirst(Page):
    form_model = 'player'
    form_fields = ['q1', 'q2', 'q3', 'q4', 'q5', 'q6']

page_sequence = [Intro, EWEfirst]