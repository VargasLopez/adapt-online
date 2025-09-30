from otree.api import *

c = cu

doc = 'Informed consent letter'

class C(BaseConstants):
    NAME_IN_URL = 'consent'
    PLAYERS_PER_GROUP = None
    NUM_ROUNDS = 1

class Subsession(BaseSubsession):
    pass

class Group(BaseGroup):
    pass

class Player(BasePlayer):
    consent = models.BooleanField(choices=[[True, 'Accept'], [False, "I don't accept"]],
                                  label='By selecting "Accept", you confirm that you have read the above information, '
                                        'understand the terms of your participation in this study, meet the '
                                        'eligibility criteria (i.e., you are 18 years or older, a US resident, '
                                        'and fluent in English), and agree to the outlined payment conditions. ')
    is_mobile = models.BooleanField()
    captcha_response = models.StringField(blank=True, label='Type HUMAN to confirm you are not a robot')

class Informed_Consent(Page):
    form_model = 'player'
    form_fields = ['consent', 'is_mobile']

    @staticmethod
    def before_next_page(player: Player, timeout_happened):
        participant = player.participant
        participant.consent = player.consent

    def error_message(player: Player, values):
        if values['is_mobile']:
            return "Sorry, this experiment does not allow mobile browsers."

class No_Consent(Page):
    @staticmethod
    def is_displayed(player: Player):
        return player.consent == 0

    @staticmethod
    def app_after_this_page(player: Player, upcoming_apps):
        if player.consent:
            return upcoming_apps[-1]

class Captcha(Page):
    form_model = 'player'
    form_fields = ['captcha_response']

    @staticmethod
    def is_displayed(player: Player):
        return bool(player.consent)

    @staticmethod
    def error_message(player: Player, values):
        answer = (values.get('captcha_response') or '').strip().lower()
        if answer != 'human':
            return "Please type the word <b>HUMAN</b> to confirm you are not a robot."


page_sequence = [Informed_Consent, Captcha, No_Consent]
