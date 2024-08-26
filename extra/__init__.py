from otree.api import *

doc = 'Extra questions'

class C(BaseConstants):
    NAME_IN_URL = 'extraquest'
    PLAYERS_PER_GROUP = None
    NUM_ROUNDS = 1

class Subsession(BaseSubsession):
    pass

class Group(BaseGroup):
    pass

def make_q(label):
    return models.IntegerField(label=label, choices=[1, 2, 3, 4, 5], widget=widgets.RadioSelect)

class Player(BasePlayer):
    # Existing extra questions
    e1 = make_q('The decision task was easy to understand.')
    e2 = make_q('The explanation of the decision task was too long.')
    e3 = make_q('I found it difficult to see significant differences between the three charities available for selection.')
    e4 = make_q('I would prefer not to donate to any of the three charities, even if there was no personal gain involved.')

    # New fields for the emotional response questions
    stressful = models.IntegerField(
        widget=widgets.RadioSelectHorizontal,
        choices=range(11),
    )
    emotional = models.IntegerField(
        widget=widgets.RadioSelectHorizontal,
        choices=range(11),
    )
    how_felt = models.LongStringField(
        label="Please describe how you felt while writing the paragraph:",
        blank=True,
    )


class EmotionalResponse(Page):
    form_model = 'player'
    form_fields = ['stressful', 'emotional', 'how_felt']

    @staticmethod
    def is_displayed(player: Player):
        return player.participant.recall not in ['C2']  # Skip if assigned to the second control condition

    def vars_for_template(player: Player):
        reflection = player.participant.vars.get('reflection', '')
        return {
            'reflection': reflection,
            'previous_how_felt': player.participant.vars.get('temp_how_felt', '')
        }

    def error_message(player, values):
        how_felt_text = values['how_felt'].strip()

        # Store the user's input in a temporary variable
        player.participant.vars['temp_how_felt'] = how_felt_text

        if how_felt_text and len(how_felt_text) < 10:
            return 'Please provide a more detailed description if you choose to fill this field.'

        # No error message means the form will not show the "Please fix the errors." message
        return None

    @staticmethod
    def before_next_page(player: Player, timeout_happened):
        # Clear the temporary storage since the user is moving forward
        if 'temp_how_felt' in player.participant.vars:
            del player.participant.vars['temp_how_felt']

class Extraquest(Page):
    form_model = 'player'
    form_fields = ['e1', 'e2', 'e3', 'e4']

page_sequence = [EmotionalResponse, Extraquest]
