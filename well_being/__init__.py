from otree.api import *

c = cu

doc = 'ONS4 Personal Well-being measure'

class C(BaseConstants):
    NAME_IN_URL = 'pwb'
    PLAYERS_PER_GROUP = None
    NUM_ROUNDS = 1

class Subsession(BaseSubsession):
    pass

class Group(BaseGroup):
    pass

class Player(BasePlayer):
    life_satisfaction = models.IntegerField(
        widget=widgets.RadioSelectHorizontal,
        choices=range(11),
    )

    worthwhile = models.IntegerField(
        widget=widgets.RadioSelectHorizontal,
        choices=range(11),
    )

    happiness = models.IntegerField(
        widget=widgets.RadioSelectHorizontal,
        choices=range(11),
    )

    anxiety = models.IntegerField(
        widget=widgets.RadioSelectHorizontal,
        choices=range(11),
    )
# PAGES
class PWB(Page):
    form_model = 'player'
    form_fields = ['life_satisfaction', 'worthwhile', 'happiness', 'anxiety']

page_sequence = [PWB]
