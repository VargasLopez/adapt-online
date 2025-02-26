from otree.api import *

doc = 'Stress slider before'

class C(BaseConstants):
    NAME_IN_URL = 'before_slider'
    PLAYERS_PER_GROUP = None
    NUM_ROUNDS = 1

class Subsession(BaseSubsession):
    pass

class Group(BaseGroup):
    pass

class Player(BasePlayer):
    slider_stress_before = models.IntegerField(
        label="On the line below, indicate how stressed you felt in the past few minutes, since the beginning of the study.",
        min=0,
        max=100,
        blank=True
    )

# PAGES
class StressSlider(Page):
    form_model = 'player'
    form_fields = ['slider_stress_before']
    def error_message(self, values):
        if values['slider_stress_before'] is None:
            return "Please answer this question before continuing."
    def vars_for_template(self):
        return {"slider_field_name": "slider_stress_before"}

page_sequence = [StressSlider]
