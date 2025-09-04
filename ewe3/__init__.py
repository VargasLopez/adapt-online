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

    covid_me = models.BooleanField(blank=True, initial=False)
    covid_others = models.BooleanField(blank=True, initial=False)
    covid_not_affected = models.BooleanField(blank=True, initial=False)
    covid_dont_know = models.BooleanField(blank=True, initial=False)

# PAGES
class EWEthird(Page):
    form_model = 'player'
    form_fields = ['q15', 'q16', 'q17', 'q18', 'q19', 'q20']


class CovidExperience(Page):
    form_model = 'player'
    form_fields = ['covid_me', 'covid_others', 'covid_not_affected', 'covid_dont_know']

    @staticmethod
    def error_message(player: Player, values):
        if not (values['covid_me'] or values['covid_others'] or values['covid_not_affected'] or values['covid_dont_know']):
            return 'Please choose at least one option before continuing.'

    @staticmethod
    def vars_for_template(player: Player):
        return dict(player=player)

page_sequence = [EWEthird, CovidExperience]