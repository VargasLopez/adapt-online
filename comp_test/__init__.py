from otree.api import *

doc = 'Comprehension test'

class C(BaseConstants):
    NAME_IN_URL = 'comprehension_test'
    PLAYERS_PER_GROUP = None
    NUM_ROUNDS = 1

class Subsession(BaseSubsession):
    pass

class Group(BaseGroup):
    pass

class Player(BasePlayer):
    num_failed_attempts = models.IntegerField(initial=0)
    failed_too_many = models.BooleanField(initial=False)
    quiz1 = models.StringField(
        label='What are the maximum points you can invest if you choose Adaptation Option A?',
        choices=['80', '70', '40'],
        widget=widgets.RadioSelect
    )
    quiz2 = models.StringField(
        label='What are the maximum points you can invest if you choose Adaptation Option B?',
        choices=['50', '60', '70'],
        widget=widgets.RadioSelect
    )
    quiz3 = models.StringField(
        label='Which investment option is more effective in reducing the risk of losing your endowment?',
        choices=['Adaptation Option A', 'Adaptation Option B'],
        widget=widgets.RadioSelect
    )
    quiz4 = models.StringField(
        label='Which investment option will eliminate the donation to the charity_recall?',
        choices=['Adaptation Option A', 'Adaptation Option B'],
        widget=widgets.RadioSelect
    )
    quiz5 = models.StringField(
        label="How many decisions will you make?",
        choices=['Two, I will choose the adaptation option and how much of my endowment to invest',
                 'One, I will choose how much of my endowment to invest in adaptation'],
        widget=widgets.RadioSelect
    )
    prolific_id = models.StringField(default=str(" "))

class Comprehension(Page):
    form_model = 'player'
    form_fields = ['quiz1', 'quiz2', 'quiz3', 'quiz4', 'quiz5']

    @staticmethod
    def error_message(player: Player, values):
        # alternatively, you could make quiz1_error_message, quiz2_error_message, etc.
        # but if you have many similar fields, this is more efficient.
        solutions = dict(quiz1='80',
                         quiz2='60',
                         quiz3='Adaptation Option B',
                         quiz4='Adaptation Option B',
                         quiz5='Two, I will choose the adaptation option and how much of my endowment to invest'
                         )

        # error_message can return a dict whose keys are field names and whose
        # values are error messages
        errors = {name: 'Please correct this answer.' for name in solutions if values[name] != solutions[name]}
        # print('errors is', errors)
        if errors:
            player.num_failed_attempts += 1
            if player.num_failed_attempts >= 3:
                player.failed_too_many = True
                # we don't return any error here; just let the user proceed to the
                # next page, but the next page is the 'failed' page that boots them
                # from the experiment.
            else:
                return errors

    @staticmethod
    def before_next_page(self, timeout_happened):
        self.prolific_id = self.participant.label

class Failed(Page):
    @staticmethod
    def is_displayed(player: Player):
        return player.failed_too_many

page_sequence = [Comprehension, Failed]