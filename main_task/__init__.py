from otree.api import *
import math

c = cu
doc = 'Main task'

# PARAMETERS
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
    use = models.IntegerField(blank=True)

    event_occurs = models.BooleanField()     # If the EWE happens (70% chance)
    loss_occurred = models.BooleanField()    # If the endowment is lost after the event
    random_weather = models.IntegerField(initial=0)

    prob = models.FloatField(blank=True)      # Store actual *percent* or fraction
    bonus = models.IntegerField(blank=True)
    drawn_probability = models.FloatField(blank=True)
    loss_probability = models.FloatField(blank=True)

# FUNCTIONS

def calculate_probability_A(x):
    L_A = 80
    frac = 1.0 - (x / L_A)
    if frac < 0:
        frac = 0
    return frac

def calculate_probability_B(x):
    L_B = 60
    frac = 1.0 - (x / L_B)
    if frac < 0:
        frac = 0
    return frac

def set_payoffs(player: Player):
    import random

    # 1) 70% chance an extreme weather event occurs
    player.random_weather = random.randint(1, 100000)
    # EWE occurs if random_weather <= 70000
    player.event_occurs = (player.random_weather <= 70000)

    # 2) Determine investment from choice
    if player.first_dec == "Adaptation Option A":
        player.use = player.use_a
        loss_probability = calculate_probability_A(player.use)
    elif player.first_dec == "Adaptation Option B":
        player.use = player.use_b
        loss_probability = calculate_probability_B(player.use)
    else:  # "Do nothing"
        player.use = 0
        loss_probability = 1.0   # 100% chance of total loss if EWE hits

    # 3) Store the numeric value (0..1) in player.loss_probability
    player.loss_probability = loss_probability
    player.prob = loss_probability * 100.0  # e.g. store as a % for display

    # 4) Determine final outcome
    #   - If the EWE does not occur => no loss => payoff = (100 - use)
    #   - If the EWE occurs => we draw random() in [0..1].
    #     If random < loss_probability => total loss => payoff=0
    #     else => payoff=(100 - use)
    if player.event_occurs:
        # second random draw for the actual loss
        player.drawn_probability = random.random()
        # If drawn_probability < loss_probability => lose everything
        player.loss_occurred = (player.drawn_probability < loss_probability)
    else:
        player.drawn_probability = 999.0  # no event => no chance of losing
        player.loss_occurred = False

    if player.loss_occurred:
        player.bonus = 0
    else:
        player.bonus = C.ENDOWMENT - player.use

    # 5) Set final payoff
    player.payoff = player.bonus

    # 6) Store in participant fields
    participant = player.participant
    participant.use = player.use
    participant.event_occurs = player.event_occurs
    participant.loss_occurred = player.loss_occurred
    participant.bonus = player.bonus
    participant.payoff = player.payoff


# PAGES

class First_decision(Page):
    form_model = 'player'
    form_fields = ['first_dec']

    @staticmethod
    def before_next_page(player: Player, timeout_happened):
        participant = player.participant
        participant.first_dec = player.first_dec

        if player.first_dec == "Do nothing":
            set_payoffs(player)


class OpA(Page):
    form_model = 'player'
    form_fields = ['use_a']

    @staticmethod
    def is_displayed(player: Player):
        return player.first_dec == "Adaptation Option A"

    @staticmethod
    def error_message(player: Player, values):
        use_a = values.get('use_a')
        if use_a in (None, ''):
            return "Please choose how many points to invest in Option A before continuing."

    def before_next_page(player: Player, timeout_happened):
        set_payoffs(player)
        participant = player.participant
        participant.use_a = player.use_a
        participant.bonus = player.bonus
        participant.bonus_a = participant.bonus / 100.0


class OpB(Page):
    form_model = 'player'
    form_fields = ['use_b']

    @staticmethod
    def is_displayed(player: Player):
        return player.first_dec == "Adaptation Option B"

    @staticmethod
    def error_message(player: Player, values):
        use_b = values.get('use_b')
        if use_b in (None, ''):
            return "Please choose how many points to invest in Option B before continuing."

    def before_next_page(player: Player, timeout_happened):
        set_payoffs(player)
        participant = player.participant
        participant.use_b = player.use_b
        participant.bonus = player.bonus
        participant.bonus_b = participant.bonus / 100.0


class FeedbackA(Page):
    @staticmethod
    def is_displayed(player: Player):
        return player.first_dec == "Adaptation Option A"

    @staticmethod
    def vars_for_template(player: Player):
        return {
            'investment': player.use_a,
            'event_occurs': player.event_occurs,
            'loss_occurred': player.loss_occurred,
            'probability': round(player.prob, 2),  # 0..100
            'bonus': player.bonus
        }


class FeedbackB(Page):
    @staticmethod
    def is_displayed(player: Player):
        return player.first_dec == "Adaptation Option B"

    @staticmethod
    def vars_for_template(player: Player):
        return {
            'investment': player.use_b,
            'event_occurs': player.event_occurs,
            'loss_occurred': player.loss_occurred,
            'probability': round(player.prob, 2),
            'bonus': player.bonus
        }


class FeedbackC(Page):

    def before_next_page(player: Player, timeout_happened):
        set_payoffs(player)
        participant = player.participant
        participant.use = player.use
        participant.bonus = player.bonus
        participant.bonus_c = participant.bonus / 100.0

    @staticmethod
    def is_displayed(player: Player):
        return player.first_dec == "Do nothing"

    @staticmethod
    def vars_for_template(player: Player):
        return {
            'event_occurs': player.event_occurs,
            'loss_occurred': player.loss_occurred,
            'probability': 70,  # 70% chance the event occurs
            'bonus': player.bonus
        }


page_sequence = [First_decision, OpA, OpB, FeedbackA, FeedbackB, FeedbackC]
