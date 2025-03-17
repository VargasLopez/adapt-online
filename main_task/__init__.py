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
    event_occurs = models.BooleanField()  # If the EWE happens (70% chance)
    loss_occurred = models.BooleanField()  # If the endowment is lost after the event
    random_weather = models.IntegerField(initial=0)
    prob = models.FloatField(blank=True)   # Store actual probability faced
    bonus = models.IntegerField(blank=True)
    drawn_probability = models.FloatField(blank=True)   # Store drawn random value
    loss_probability = models.FloatField(blank=True)  # Store calculated loss probability

# ✅ FUNCTIONS

def calculate_probability_A(x):
    P0 = 1  # ✅ Baseline loss probability when hit (100%)
    L_A = 80
    k_A = 0.02
    return P0 * (1 - x / L_A) * math.exp(-k_A * x)

def calculate_probability_B(x):
    P0 = 1  # ✅ Baseline loss probability when hit (100%)
    L_B = 60
    k_B = 0.08
    return P0 * (1 - x / L_B) * math.exp(-k_B * x)

def set_payoffs(player: Player):
    import random

    # ✅ Step 1: Determine if EWE occurs — fixed 70% chance
    player.random_weather = random.randint(1, 100000)
    player.event_occurs = player.random_weather <= 70000  # ✅ 70% probability of event occurring

    # ✅ Step 2: Generate use based on decision
    if player.first_dec == "Adaptation Option A":
        player.use = player.use_a
        loss_probability = calculate_probability_A(player.use)
    elif player.first_dec == "Adaptation Option B":
        player.use = player.use_b
        loss_probability = calculate_probability_B(player.use)
    elif player.first_dec == "Do nothing":
        player.use = 0
        loss_probability = 1  # ✅ If no adaptation, loss probability = 100%

    # ✅ Step 3: Store actual probability faced
    player.prob = loss_probability * 100
    player.loss_probability = loss_probability

    # ✅ Step 4: Determine outcome based on loss probability
    player.drawn_probability = random.random()  # ✅ Store drawn value for debugging
    player.loss_occurred = player.event_occurs and player.drawn_probability < loss_probability

    if player.loss_occurred:
            player.bonus = 0
    else:
            player.bonus = C.ENDOWMENT - player.use

    # ✅ Step 5: Set final payoff
    player.payoff = player.bonus

    # ✅ Step 6: Save outcome to participant data (without overwriting)
    participant = player.participant
    participant.use = player.use
    participant.event_occurs = player.event_occurs
    participant.loss_occurred = player.loss_occurred
    participant.bonus = player.bonus
    participant.payoff = player.payoff


# ✅ PAGES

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

    def before_next_page(player: Player, timeout_happened):
        set_payoffs(player)
        participant = player.participant
        participant.use_a = player.use_a
        participant.bonus = player.bonus
        participant.bonus_a = participant.bonus / 100

class OpB(Page):
    form_model = 'player'
    form_fields = ['use_b']

    @staticmethod
    def is_displayed(player: Player):
        return player.first_dec == "Adaptation Option B"

    def before_next_page(player: Player, timeout_happened):
        set_payoffs(player)
        participant = player.participant
        participant.use_b = player.use_b
        participant.bonus = player.bonus
        participant.bonus_b = participant.bonus / 100

# ✅ FEEDBACK PAGES
class FeedbackA(Page):
    form_model = 'player'

    @staticmethod
    def is_displayed(player: Player):
        return player.first_dec == "Adaptation Option A"

    @staticmethod
    def vars_for_template(player: Player):
        return {
            'investment': player.use_a,
            'event_occurs': player.event_occurs,
            'loss_occurred': player.loss_occurred,
            'probability': round(player.prob, 2),
            'bonus': player.bonus
        }

class FeedbackB(Page):
    form_model = 'player'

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
    form_model = 'player'

    def before_next_page(player: Player, timeout_happened):
        set_payoffs(player)
        participant = player.participant
        participant.use = player.use
        participant.bonus = player.bonus
        participant.bonus_c = participant.bonus / 100

    @staticmethod
    def is_displayed(player: Player):
        return player.first_dec == "Do nothing"

    @staticmethod
    def vars_for_template(player: Player):
        return {
            'event_occurs': player.event_occurs,
            'loss_occurred': player.loss_occurred,
            'probability': 70,  # ✅ Fixed 70% chance of event occurring
            'bonus': player.bonus
        }

# ✅ PAGE SEQUENCE
page_sequence = [First_decision, OpA, OpB, FeedbackA, FeedbackB, FeedbackC]
