from otree.api import *

doc = 'PANAS (positive and negative affect schedule) Short Form (I-PANAS-SF)'

class C(BaseConstants):
    NAME_IN_URL = 'panas'
    PLAYERS_PER_GROUP = None
    NUM_ROUNDS = 1
    FIELDS = [
        'upset',
        'hostile',
        'alert',
        'ashamed',
        'inspired',
        'nervous',
        'determined',
        'attentive',
        'afraid',
        'active',
    ]
    POSITIVE_FIELDS = [
        'alert',
        'inspired',
        'determined',
        'attentive',
        'active',
    ]
    NEGATIVE_FIELDS = [
        'upset',
        'hostile',
        'ashamed',
        'nervous',
        'afraid',
    ]

    # make sure each field is counted exactly once
    assert sorted(FIELDS) == sorted(POSITIVE_FIELDS + NEGATIVE_FIELDS)

class Subsession(BaseSubsession):
    pass

class Group(BaseGroup):
    pass

def make_q(label):
    return models.IntegerField(label=label, choices=[1, 2, 3, 4, 5], widget=widgets.RadioSelect)

class Player(BasePlayer):
    upset = make_q('Upset')
    hostile = make_q('Hostile')
    alert = make_q('Alert')
    ashamed = make_q('Ashamed')
    inspired = make_q('Inspired')
    nervous = make_q('Nervous')
    determined = make_q('Determined')
    attentive = make_q('Attentive')
    afraid = make_q('Afraid')
    active = make_q('Active')

    positive_affect_score = models.IntegerField()
    negative_affect_score = models.IntegerField()

# PAGES
class Survey(Page):
    form_model = 'player'
    form_fields = C.FIELDS

    @staticmethod
    def before_next_page(player: Player, timeout_happened):
        player.positive_affect_score = sum(getattr(player, f) for f in C.POSITIVE_FIELDS)
        player.negative_affect_score = sum(getattr(player, f) for f in C.NEGATIVE_FIELDS)

page_sequence = [Survey]