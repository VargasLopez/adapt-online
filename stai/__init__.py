from otree.api import *

doc = 'State-Trait Anxiety Inventory (STAI, but without the Trait) - reduced STAI-6'

class C(BaseConstants):
    NAME_IN_URL = 'stai'
    PLAYERS_PER_GROUP = None
    NUM_ROUNDS = 1
    FIELDS = [
        'calm',
        'tense',
        'upset',
        'relaxed',
        'worried',
        'content',
    ]
    ANXIETY_REDUCING_FIELDS = [
        'calm',
        'relaxed',
        'content',
    ]
    ANXIETY_INDUCING_FIELDS = [
        'tense',
        'upset',
        'worried',
    ]

    # make sure each field is counted exactly once
    assert sorted(FIELDS) == sorted(ANXIETY_INDUCING_FIELDS + ANXIETY_REDUCING_FIELDS)

class Subsession(BaseSubsession):
    pass

class Group(BaseGroup):
    pass

def make_q(label):
    return models.IntegerField(label=label, choices=[1, 2, 3, 4], widget=widgets.RadioSelect)

class Player(BasePlayer):
    calm = make_q('Calm')
    tense = make_q('Tense')
    upset = make_q('Upset')
    relaxed = make_q('Relaxed')
    worried = make_q('Worried')
    content = make_q('Content')

    stai_score = models.IntegerField()

    anxiety_inducing = models.IntegerField()
    anxiety_reducing = models.IntegerField()

# PAGES
class Stai(Page):
    form_model = 'player'
    form_fields = C.FIELDS

    @staticmethod
    def before_next_page(player: Player, timeout_happened):
        player.stai_score = (sum(getattr(player, f) for f in C.ANXIETY_INDUCING_FIELDS)
                             - sum(getattr(player, f) for f in C.ANXIETY_REDUCING_FIELDS))
        player.anxiety_inducing = sum(getattr(player, f) for f in C.ANXIETY_INDUCING_FIELDS)
        player.anxiety_reducing = sum(getattr(player, f) for f in C.ANXIETY_REDUCING_FIELDS)

page_sequence = [Stai]
