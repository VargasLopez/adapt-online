from otree.api import *

c = cu

doc = 'Risk time questions'

class C(BaseConstants):
    NAME_IN_URL = 'risk_time'
    PLAYERS_PER_GROUP = None
    NUM_ROUNDS = 1

class Subsession(BaseSubsession):
    pass

class Group(BaseGroup):
    pass

class Player(BasePlayer):
    risk = models.IntegerField(
        widget=widgets.RadioSelectHorizontal,
        choices=[0, 1, 2, 3, 4, 5, 6, 7, 8, 9, 10]
    )

    time = models.IntegerField(
        widget=widgets.RadioSelectHorizontal,
        choices=[0, 1, 2, 3, 4, 5, 6, 7, 8, 9, 10]
    )

class Risk_time(Page):
    form_model = 'player'
    form_fields = ['risk', 'time']

page_sequence = [Risk_time]