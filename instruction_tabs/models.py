from otree.api import (
    models,
    widgets,
    BaseConstants,
    BaseSubsession,
    BaseGroup,
    BasePlayer,
    Currency as c,
    currency_range,
)

author = 'Christian König gen. Kersting, modified by Adrian Vargas López'

doc = 'Multi-screen instructions on a single oTree Page.'

class Constants(BaseConstants):
    name_in_url = 'instruction_tabs'
    players_per_group = None
    num_rounds = 1

class Subsession(BaseSubsession):
    pass

class Group(BaseGroup):
    pass

class Player(BasePlayer):
    button_clicks_a = models.IntegerField(initial=0)
    button_clicks_b = models.IntegerField(initial=0)

