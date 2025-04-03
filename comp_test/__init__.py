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

    quiz1_errors = models.IntegerField(initial=0)
    quiz2_errors = models.IntegerField(initial=0)
    quiz3_errors = models.IntegerField(initial=0)
    quiz4_errors = models.IntegerField(initial=0)
    quiz5_errors = models.IntegerField(initial=0)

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
        label='Which investment option is more cost-effective in reducing the risk of losing your endowment?',
        choices=['Adaptation Option A', 'Adaptation Option B'],
        widget=widgets.RadioSelect
    )
    quiz4 = models.StringField(
        label='Which investment option will eliminate the donation to the charity?',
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
        # Correct answers
        solutions = {
            'quiz1': '80',
            'quiz2': '60',
            'quiz3': 'Adaptation Option B',
            'quiz4': 'Adaptation Option B',
            'quiz5': 'Two, I will choose the adaptation option and how much of my endowment to invest'
        }

        # Specific feedback messages
        feedback = {
            'quiz1': "Correct your answer: Remember, the maximum points you can invest in Adaptation Option A is 80.",
            'quiz2': "Correct your answer: The correct answer is 60. Adaptation Option B allows you to invest up to "
                     "60 points.",
            'quiz3': "Correct your answer: Adaptation Option B is the most cost-effective in reducing risk.",
            'quiz4': "Correct your answer: Only Adaptation Option B will eliminate the donation to charity.",
            'quiz5': "Correct your answer: You will make two decisions, 1) choosing the adaptation option and "
                     "2) how much to invest."
        }

        # Generate errors only for incorrect answers
        errors = {name: feedback[name] for name in solutions if values[name] != solutions[name]}

        if errors:
            player.num_failed_attempts += 1

            # Also increment each question's error counter
            for qname in errors.keys():
                # e.g. qname = 'quiz1'
                error_field = f'{qname}_errors'  # => 'quiz1_errors'
                setattr(player, error_field, getattr(player, error_field) + 1)

            if player.num_failed_attempts >= 3:
                player.failed_too_many = True  # Redirect to 'Failed' page
            else:
                return errors  # Return specific feedback

    @staticmethod
    def before_next_page(player, timeout_happened):
        player.prolific_id = player.participant.label

class Failed(Page):
    @staticmethod
    def is_displayed(player: Player):
        return player.failed_too_many

page_sequence = [Comprehension, Failed]
