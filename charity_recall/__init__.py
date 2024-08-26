from otree.api import *

c = cu

doc = 'Charity selection and Recall exercise'

class C(BaseConstants):
    NAME_IN_URL = 'charity_recall'
    PLAYERS_PER_GROUP = None
    NUM_ROUNDS = 1
    TREATMENTS = ['C', 'C2', 'T1', 'T2']

class Subsession(BaseSubsession):
    pass

def creating_session(subsession: Subsession):
    import random
    import itertools

    #treatments = itertools.cycle(C.TREATMENTS)
    players = subsession.get_players()
    #random.shuffle(players)

    session = subsession.session
    session.vars['treatments'] = {t: 0 for t in C.TREATMENTS}

    for p in players:
        participant = p.participant

    #    treatment = next(treatments)
    #    participant.recall = treatment
    #    p.recall = treatment

class Group(BaseGroup):
    pass

class Player(BasePlayer):
    charity = models.StringField(
        choices=['WWF', '350', 'Climate Foundation'],
        widget=widgets.RadioSelect,
    )
    recall = models.StringField()
    reflection = models.LongStringField(
        label='',
        blank=True,
    )

#FUNCTIONS
def assign_treatment(player: Player):
    import random
    svars = player.session.vars
    num_min_assignment = min(svars['treatments'].values())
    treatments = [t for t, v in svars['treatments'].items() if v == num_min_assignment]
    treatment = random.choice(treatments)
    player.recall = treatment
    player.participant.recall = treatment
    svars['treatments'][treatment] += 1

class Charity_selection(Page):
    form_model = 'player'
    form_fields = ['charity']

    @staticmethod
    def before_next_page(player: Player, timeout_happened):
        participant = player.participant
        participant.charity = player.charity
        assign_treatment(player)

class Recall(Page):
    form_model = 'player'
    form_fields = ['reflection']

    @staticmethod
    def is_displayed(player: Player):
        return player.recall not in ['C2']  # Skip this page if assigned to the second control condition

    def error_message(player, values):
        reflection_text = values['reflection'].strip()

        # Store the user's input in player.temp_reflection so it can be restored
        player.participant.vars['temp_reflection'] = reflection_text

        if not reflection_text:
            return 'Please write a reflection before proceeding to the next page.'

        if len(reflection_text) < 50:
            return 'Your reflection is too short. Please write at least 2 sentences before proceeding.'

    def vars_for_template(player: Player):
        # Use the stored reflection if it exists
        return {
            'previous_input': player.participant.vars.get('temp_reflection', '')
        }

    @staticmethod
    def before_next_page(player: Player, timeout_happened):
        # Clear the temporary storage since the user is moving forward
        if 'temp_reflection' in player.participant.vars:
            del player.participant.vars['temp_reflection']

    @staticmethod
    def before_next_page(player: Player, timeout_happened):
        participant = player.participant

        # Save the reflection permanently in participant.vars['reflection']
        participant.vars['reflection'] = player.reflection

        # Clear the temporary storage since the user is moving forward
        if 'temp_reflection' in participant.vars:
            del participant.vars['temp_reflection']

page_sequence = [Charity_selection, Recall]