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


class StressSliderAfter(Page):
    form_model = 'player'

    # Show only the slider if participant.recall == 'control'.
    # Otherwise, show slider + emotional + how_felt.
    def get_form_fields(player: Player):
        if player.participant.recall == 'control':
            return ['slider_stress_after']
        else:
            return ['slider_stress_after', 'emotional', 'how_felt']

    # Modified error_message: return a dict of field errors so that partial answers aren’t lost.
    def error_message(player: Player, values):
        errors = {}
        # Everyone must provide the slider answer.
        if values.get('slider_stress_after') is None:
            errors['slider_stress_after'] = "Answer before continuing."

        # For non-control participants, check the how_felt field.
        if 'how_felt' in values:
            how_felt_text = values['how_felt'].strip()
            # Save the temporary how_felt so it can be re-displayed if needed.
            player.participant.vars['temp_how_felt'] = how_felt_text
            # If something was written but it's too short:
            if how_felt_text and len(how_felt_text) < 10:
                errors['how_felt'] = 'Please provide a more detailed description if you choose to fill this field.'

        return errors if errors else None

    # Pass the temporary how_felt (if any) to the templates.
    @staticmethod
    def vars_for_template(player: Player):
        return {
            'slider_field_name': 'slider_stress_after',
            'previous_how_felt': player.participant.vars.get('temp_how_felt', '')
        }

    @staticmethod
    def before_next_page(player: Player, timeout_happened):
        # Clear temporary how_felt on successful submission.
        if 'temp_how_felt' in player.participant.vars:
            del player.participant.vars['temp_how_felt']


page_sequence = [StressSliderAfter]
