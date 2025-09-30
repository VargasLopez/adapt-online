from otree.api import *

doc = 'Extreme weather event experience 1'

class C(BaseConstants):
    NAME_IN_URL = 'ewe1'
    PLAYERS_PER_GROUP = None
    NUM_ROUNDS = 1

class Subsession(BaseSubsession):
    pass

class Group(BaseGroup):
    pass

class Player(BasePlayer):
    # 6 impacts x 4 checkboxes each => 24 BooleanFields
    q1_1 = models.BooleanField(blank=True, initial=False)
    q1_2 = models.BooleanField(blank=True, initial=False)
    q1_3 = models.BooleanField(blank=True, initial=False)
    q1_4 = models.BooleanField(blank=True, initial=False)

    q2_1 = models.BooleanField(blank=True, initial=False)
    q2_2 = models.BooleanField(blank=True, initial=False)
    q2_3 = models.BooleanField(blank=True, initial=False)
    q2_4 = models.BooleanField(blank=True, initial=False)

    q3_1 = models.BooleanField(blank=True, initial=False)
    q3_2 = models.BooleanField(blank=True, initial=False)
    q3_3 = models.BooleanField(blank=True, initial=False)
    q3_4 = models.BooleanField(blank=True, initial=False)

    q4_1 = models.BooleanField(blank=True, initial=False)
    q4_2 = models.BooleanField(blank=True, initial=False)
    q4_3 = models.BooleanField(blank=True, initial=False)
    q4_4 = models.BooleanField(blank=True, initial=False)

    q5_1 = models.BooleanField(blank=True, initial=False)
    q5_2 = models.BooleanField(blank=True, initial=False)
    q5_3 = models.BooleanField(blank=True, initial=False)
    q5_4 = models.BooleanField(blank=True, initial=False)

    q6_1 = models.BooleanField(blank=True, initial=False)
    q6_2 = models.BooleanField(blank=True, initial=False)
    q6_3 = models.BooleanField(blank=True, initial=False)
    q6_4 = models.BooleanField(blank=True, initial=False)

class EWEfirst(Page):
    form_model = 'player'
    form_fields = [
        'q1_1', 'q1_2', 'q1_3', 'q1_4',
        'q2_1', 'q2_2', 'q2_3', 'q2_4',
        'q3_1', 'q3_2', 'q3_3', 'q3_4',
        'q4_1', 'q4_2', 'q4_3', 'q4_4',
        'q5_1', 'q5_2', 'q5_3', 'q5_4',
        'q6_1', 'q6_2', 'q6_3', 'q6_4',
    ]

    @staticmethod
    def error_message(player: Player, values):
        for field_name in EWEfirst.form_fields:
            setattr(player, field_name, values[field_name])

        for i in range(1, 7):
            if not (values[f'q{i}_1'] or values[f'q{i}_2'] or values[f'q{i}_3'] or values[f'q{i}_4']):
                return 'Please answer <b>each</b> row before continuing.'

    @staticmethod
    def vars_for_template(player: Player):
        return dict(player=player)

page_sequence = [EWEfirst]