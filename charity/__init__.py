from otree.api import *

c = cu

doc = 'Charity selection'

class C(BaseConstants):
    NAME_IN_URL = 'charity'
    PLAYERS_PER_GROUP = None
    NUM_ROUNDS = 1

class Subsession(BaseSubsession):
    pass

class Group(BaseGroup):
    pass

class Player(BasePlayer):
    charity = models.StringField(
        choices=['WWF', '350', 'Climate Foundation'],
        widget=widgets.RadioSelect,
    )


class Charity_selection(Page):
    form_model = 'player'
    form_fields = ['charity']

    def error_message(self, values):
        if not values['charity']:
            return 'Please choose a charity before going to the following page.'

    @staticmethod
    def before_next_page(player: Player, timeout_happened):
        participant = player.participant
        participant.charity = player.charity

page_sequence = [Charity_selection]