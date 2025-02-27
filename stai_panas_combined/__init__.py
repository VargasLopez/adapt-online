from otree.api import *

doc = 'Combined STAI + PANAS in one app, with 4 pages and 2 templates.'


class C(BaseConstants):
    NAME_IN_URL = 'stai_panas_combined'
    PLAYERS_PER_GROUP = None
    NUM_ROUNDS = 1

    # STAI fields (renamed so they don't clash with PANAS)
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

    # PANAS fields (renamed to avoid collisions)
    PANAS_FIELDS = [
        'panas_upset',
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
    PANAS_POSITIVE = ['alert', 'inspired', 'determined', 'attentive', 'active']
    PANAS_NEGATIVE = ['panas_upset', 'hostile', 'ashamed', 'nervous', 'afraid']


class Subsession(BaseSubsession):
    @staticmethod
    def creating_session(subsession):
        import random
        print("DEBUG: creating_session IS RUNNING!")

        players = subsession.get_players()
        if not players:
            print("DEBUG: No players found in subsession!")
        else:
            print(f"DEBUG: Found {len(players)} players.")
            for p in players:
                p.participant.vars['stai_first'] = random.choice([True, False])
                print(f"DEBUG: Participant {p.id_in_group} - stai_first = {p.participant.vars['stai_first']}")


class Group(BaseGroup):
    pass


def stai_q(label):
    return models.IntegerField(
        label=label,
        choices=[1, 2, 3, 4],  # STAI scale
        widget=widgets.RadioSelect
    )


def panas_q(label):
    return models.IntegerField(
        label=label,
        choices=[1, 2, 3, 4, 5],  # PANAS scale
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

    # PANAS
    panas_upset = panas_q('Upset')
    hostile = panas_q('Hostile')
    alert = panas_q('Alert')
    ashamed = panas_q('Ashamed')
    inspired = panas_q('Inspired')
    nervous = panas_q('Nervous')
    determined = panas_q('Determined')
    attentive = panas_q('Attentive')
    afraid = panas_q('Afraid')
    active = panas_q('Active')

    panas_positive_score = models.IntegerField()
    panas_negative_score = models.IntegerField()


# --- PAGE CLASSES ---

class StaiFirst(Page):
    """Displayed only if stai_first==True. Uses stai_page.html."""
    form_model = 'player'
    form_fields = C.STAI_FIELDS

    @staticmethod
    def is_displayed(player: Player):
        if 'stai_first' not in player.participant.vars:
            import random
            player.participant.vars['stai_first'] = random.choice([True, False])
            print(
                f"DEBUG: Assigned stai_first = {player.participant.vars['stai_first']} for Player {player.id_in_group}")

        print(f"DEBUG: Player {player.id_in_group} - stai_first = {player.participant.vars['stai_first']}")
        return player.participant.vars['stai_first']

    @staticmethod
    def before_next_page(player: Player, timeout_happened):
        # compute STAI
        player.stai_anxiety_inducing = sum(getattr(player, f) for f in C.STAI_ANXIETY_INDUCING)
        player.stai_anxiety_reducing = sum(getattr(player, f) for f in C.STAI_ANXIETY_REDUCING)
        player.stai_score = player.stai_anxiety_inducing - player.stai_anxiety_reducing


class PanasSecond(Page):
    """Displayed only if stai_first==True => second page is PANAS."""
    form_model = 'player'
    form_fields = C.PANAS_FIELDS

    @staticmethod
    def is_displayed(player: Player):
        return player.participant.vars.get('stai_first', False)

    @staticmethod
    def before_next_page(player: Player, timeout_happened):
        # compute PANAS
        player.panas_positive_score = sum(getattr(player, f) for f in C.PANAS_POSITIVE)
        player.panas_negative_score = sum(getattr(player, f) for f in C.PANAS_NEGATIVE)


class PanasFirst(Page):
    """Displayed only if stai_first==False => first page is PANAS."""
    form_model = 'player'
    form_fields = C.PANAS_FIELDS

    @staticmethod
    def is_displayed(player: Player):
        return not player.participant.vars.get('stai_first', False)

    @staticmethod
    def before_next_page(player: Player, timeout_happened):
        # compute PANAS
        player.panas_positive_score = sum(getattr(player, f) for f in C.PANAS_POSITIVE)
        player.panas_negative_score = sum(getattr(player, f) for f in C.PANAS_NEGATIVE)


class StaiSecond(Page):
    """Displayed only if stai_first==False => second page is STAI."""
    form_model = 'player'
    form_fields = C.STAI_FIELDS

    @staticmethod
    def is_displayed(player: Player):
        return not player.participant.vars.get('stai_first', False)

    @staticmethod
    def before_next_page(player: Player, timeout_happened):
        # compute STAI
        player.stai_anxiety_inducing = sum(getattr(player, f) for f in C.STAI_ANXIETY_INDUCING)
        player.stai_anxiety_reducing = sum(getattr(player, f) for f in C.STAI_ANXIETY_REDUCING)
        player.stai_score = player.stai_anxiety_inducing - player.stai_anxiety_reducing


page_sequence = [StaiFirst, PanasSecond, PanasFirst, StaiSecond]
