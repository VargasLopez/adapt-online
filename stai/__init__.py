from otree.api import *

doc = 'State-Trait Anxiety Inventory (STAI)'


class C(BaseConstants):
    NAME_IN_URL = 'stai'
    PLAYERS_PER_GROUP = None
    NUM_ROUNDS = 1

    STAI_FIELDS = [
        'stai_calm',
        'stai_tense',
        'stai_upset',
        'stai_relaxed',
        'stai_worried',
        'stai_content',
    ]
    STAI_ANXIETY_INDUCING = ['stai_tense', 'stai_upset', 'stai_worried']
    STAI_ANXIETY_REDUCING = ['stai_calm', 'stai_relaxed', 'stai_content']


class Subsession(BaseSubsession):
    pass


class Group(BaseGroup):
    pass


def stai_q(label):
    return models.IntegerField(
        label=label,
        choices=[1, 2, 3, 4],  # STAI scale
        widget=widgets.RadioSelect
    )


class Player(BasePlayer):
    # STAI
    stai_calm = stai_q('Calm')
    stai_tense = stai_q('Tense')
    stai_upset = stai_q('Upset')
    stai_relaxed = stai_q('Relaxed')
    stai_worried = stai_q('Worried')
    stai_content = stai_q('Content')

    stai_anxiety_inducing = models.IntegerField()
    stai_anxiety_reducing = models.IntegerField()
    stai_score = models.IntegerField()


# --- PAGE CLASS ---

class Stai(Page):
    form_model = 'player'
    form_fields = C.STAI_FIELDS

    @staticmethod
    def before_next_page(player: Player, timeout_happened):
        player.stai_anxiety_inducing = sum(getattr(player, f) for f in C.STAI_ANXIETY_INDUCING)
        player.stai_anxiety_reducing = sum(getattr(player, f) for f in C.STAI_ANXIETY_REDUCING)
        player.stai_score = player.stai_anxiety_inducing - player.stai_anxiety_reducing


page_sequence = [Stai]
