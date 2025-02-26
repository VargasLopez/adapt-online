from otree.api import *

doc = 'Stress slider after'

class C(BaseConstants):
    NAME_IN_URL = 'after_slider'
    PLAYERS_PER_GROUP = None
    NUM_ROUNDS = 1

class Subsession(BaseSubsession):
    pass

class Group(BaseGroup):
    pass

class Player(BasePlayer):
    slider_stress_after = models.IntegerField(
        min=0,
        max=100,
        blank=True
    )
    emotional = models.IntegerField(
        widget=widgets.RadioSelectHorizontal,
        choices=range(11),
    )
    how_felt = models.LongStringField(
        label="Please describe how you felt while writing the paragraph:",
        blank=True,
    )

# PAGES
class StressSliderAfter(Page):
    form_model = 'player'

    # DYNAMIC fields: if recall == 'control', only slider_stress_after
    # otherwise, also ask emotional & how_felt
    def get_form_fields(player: Player):
        if player.participant.recall == 'control':
            return ['slider_stress_after']
        else:
            return ['slider_stress_after', 'emotional', 'how_felt']

    def error_message(player: Player, values):
        # 1) Everyone must provide the slider
        if values['slider_stress_after'] is None:
            return "Answer before continuing."

        # 2) If we're also collecting how_felt, check length
        if 'how_felt' in values:  # means we're not in 'control'
            how_felt_text = values['how_felt'].strip()

            # Save partial text
            player.participant.vars['temp_how_felt'] = how_felt_text

            if how_felt_text and len(how_felt_text) < 10:
                return 'Please provide a more detailed description if you choose to fill this field.'

        # No error
        return None

    @staticmethod
    def vars_for_template(player: Player):
        reflection_text = player.participant.vars.get('reflection', '')
        return {
            'slider_field_name': 'slider_stress_after',
            'reflection': reflection_text,
            'previous_how_felt': player.participant.vars.get('temp_how_felt', '')
        }

    @staticmethod
    def before_next_page(player: Player, timeout_happened):
        # Clear the temporary storage since the user is moving forward
        if 'temp_how_felt' in player.participant.vars:
            del player.participant.vars['temp_how_felt']

page_sequence = [StressSliderAfter]
