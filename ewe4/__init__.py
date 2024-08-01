from otree.api import *

doc = 'Extreme weather event experience 4'

class C(BaseConstants):
    NAME_IN_URL = 'ewe4'
    PLAYERS_PER_GROUP = None
    NUM_ROUNDS = 1

class Subsession(BaseSubsession):
    pass

class Group(BaseGroup):
    pass

class Player(BasePlayer):
    comment = models.LongStringField(
        label='',
        blank=True,
    )

class EWEOpen(Page):
    form_model = 'player'
    form_fields = ['comment']

page_sequence = [EWEOpen]