from otree.api import *

c = cu

doc = 'Charity knowledge questions'

class C(BaseConstants):
    NAME_IN_URL = 'charity_know'
    PLAYERS_PER_GROUP = None
    NUM_ROUNDS = 1

class Subsession(BaseSubsession):
    pass

class Group(BaseGroup):
    pass

class Player(BasePlayer):
    familiar = models.StringField(choices=['Extremely familiar', 'Moderately familiar', 'Somewhat familiar',
                                           'Slightly familiar', 'Not at all familiar'],
                                  label='How familiar are you with the work of this charity_recall?')
    positive = models.StringField(choices=['Strongly agree', 'Agree', 'Neither agree nor disagree',
                                           'Strongly disagree', 'Disagree'],
                                  label='Do you agree with the following statement? '
                                        '<i>The image I have of this charity_recall is positive</i>.')
    good = models.StringField(choices=['To a great extent', 'Somewhat', 'Very little', 'Not at all', 'Don\'t know'],
                              label='Do you believe this charity_recall does good work?')

class Charityknow(Page):
    form_model = 'player'
    form_fields = ['familiar', 'positive', 'good']

page_sequence = [Charityknow]