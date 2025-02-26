from otree.api import *

c = cu

doc = 'Main task'

class C(BaseConstants):
    NAME_IN_URL = 'main_task'
    PLAYERS_PER_GROUP = None
    NUM_ROUNDS = 1
    ENDOWMENT = 100
    MAX_A = 80
    MIN_A = 1
    MAX_B = 60
    MIN_B = 1

class Subsession(BaseSubsession):
    pass

class Group(BaseGroup):
    pass

class Player(BasePlayer):
    first_dec = models.StringField(
        choices=[['Adaptation Option A', 'Adaptation Option A'],
                 ['Adaptation Option B', 'Adaptation Option B'],
                 ['Do nothing', 'Do nothing']],
        label='Which option do you choose?',
        widget=widgets.RadioSelect,
    )

    use_a = models.IntegerField(max=C.MAX_A, min=C.MIN_A, blank=True)
    use_b = models.IntegerField(max=C.MAX_B, min=C.MIN_B, blank=True)
    use = models.IntegerField()
    hit = models.IntegerField()
    random_weather = models.IntegerField(initial=0)
    prob = models.IntegerField()
    bonus = models.IntegerField()

# FUNCTIONS
def set_payoffs(player: Player):
    import random
    # determine weather event
    player.random_weather = random.randint(1, 100000)

    # generate use based on decision
    if player.first_dec == "Adaptation Option A":
        player.use = player.use_a
    if player.first_dec == "Adaptation Option B":
        player.use = player.use_b
    if player.first_dec == "Do nothing":
        player.use = 0

    # calculate threshold based on investment
    if player.first_dec == "Adaptation Option A":
        player.prob = 70000 - player.use * 875
    if player.first_dec == "Adaptation Option B":
        player.prob = 70000 - player.use * 1156
    if player.first_dec == "Do nothing":
        player.prob = 70000

    if player.random_weather > player.prob:
        player.hit = 0
        player.bonus = C.ENDOWMENT - player.use
    if player.random_weather <= player.prob:
        player.hit = 1
        player.bonus = 0

    player.payoff = player.bonus

    participant = player.participant
    participant.bonus = player.bonus
    participant.payoff = player.payoff

# PAGES
class First_decision(Page):
    form_model = 'player'
    form_fields = ['first_dec']

    def before_next_page(player: Player, timeout_happened):
        if player.first_dec == "Do nothing":
            set_payoffs(player)

    @staticmethod
    def before_next_page(player: Player, timeout_happened):
        participant = player.participant
        participant.first_dec = player.first_dec

class OpA(Page):
    form_model = 'player'
    form_fields = ['use_a']

    @staticmethod
    def error_message(player, values):
        if values['use_a'] is None:
            return "Please answer this question before continuing."

    @staticmethod
    def is_displayed(player: Player):
        return player.first_dec == "Adaptation Option A"

    def before_next_page(player: Player, timeout_happened):
        set_payoffs(player)
        participant = player.participant
        participant.use_a = player.use_a
        participant.hit = player.hit
        participant.bonus = player.bonus
        participant.bonus_a = participant.bonus / 100

class OpB(Page):

    form_model = 'player'
    form_fields = ['use_b']

    @staticmethod
    def error_message(player, values):
        if values['use_b'] is None:
            return "Please answer this question before continuing."

    @staticmethod
    def is_displayed(player: Player):
        return player.first_dec == "Adaptation Option B"

    def before_next_page(player: Player, timeout_happened):
        set_payoffs(player)
        participant = player.participant
        participant.use_b = player.use_b
        participant.hit = player.hit
        participant.bonus = player.bonus
        participant.bonus_b = participant.bonus / 100

class FeedbackA(Page):
    form_model = 'player'

    @staticmethod
    def is_displayed(player: Player):
        return player.first_dec == "Adaptation Option A"

class FeedbackB(Page):
    form_model = 'player'

    @staticmethod
    def is_displayed(player: Player):
        return player.first_dec == "Adaptation Option B"

class FeedbackC(Page):
    form_model = 'player'

    def before_next_page(player: Player, timeout_happened):
        set_payoffs(player)
        participant = player.participant
        participant.use = player.use
        participant.hit = player.hit
        participant.bonus = player.bonus
        participant.bonus_c = participant.bonus / 100

    @staticmethod
    def is_displayed(player: Player):
        return player.first_dec == "Do nothing"

page_sequence = [First_decision, OpA, OpB, FeedbackA, FeedbackB, FeedbackC]
