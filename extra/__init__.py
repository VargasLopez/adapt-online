from otree.api import *

doc = ' Extra questions '

class C(BaseConstants):
    NAME_IN_URL = 'extraquest'
    PLAYERS_PER_GROUP = None
    NUM_ROUNDS = 1

class Subsession(BaseSubsession):
    pass

class Group(BaseGroup):
    pass

def make_q(label):
    return models.IntegerField(label=label, choices=[1, 2, 3, 4, 5], widget=widgets.RadioSelect)

class Player(BasePlayer):
    e1 = make_q('The decision task was easy to understand.')
    e2 = make_q('The explanation of the decision task was too long.')
    e3 = make_q('I found it difficult to see significant differences between the three charities available for selection.')
    e4 = make_q('I would prefer not to donate to any of the three charities, even if there was no personal gain involved.')

class Extraquest(Page):
    form_model = 'player'
    form_fields = ['e1', 'e2', 'e3', 'e4']

page_sequence = [Extraquest]