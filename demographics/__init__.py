from otree.api import *
import random
import json

c = cu

doc = 'Demographic questions'

class C(BaseConstants):
    NAME_IN_URL = 'demographics'
    PLAYERS_PER_GROUP = None
    NUM_ROUNDS = 1

class Subsession(BaseSubsession):
    pass

class Group(BaseGroup):
    pass

class Player(BasePlayer):
    age = models.IntegerField(label='What is your age?', max=100, min=18)
    gender = models.IntegerField(choices=[[0, 'Woman'],
                                          [1, 'Man'],
                                          [2, 'Non-binary'],
                                          [3, 'Prefer not to answer']],
                                 label='How do you identify?',
                                 widget=widgets.RadioSelect)
    marital_status = models.IntegerField(choices=[[1, 'Married'],
                                                  [2, 'Widowed'],
                                                  [3, 'Divorced'],
                                                  [4, 'Separated'],
                                                  [5, 'Never married']],
                                         label='Are you now married, widowed, divorced, separated or never married?',
                                         widget=widgets.RadioSelect)
    education = models.IntegerField(choices=[[1, 'Less than high school degree'],
                                             [2, 'High school degree or equivalent (e.g., GED)'],
                                             [3, 'Some college but no degree'],
                                             [4, 'Associate degree'],
                                             [5, 'Bachelor degree'],
                                             [6, 'Graduate degree']],
                                    label='What is the highest level of school you have completed or the highest degree you have received?',
                                    widget=widgets.RadioSelect)
    employment = models.IntegerField(choices=[[1, 'Employed, working 1-39 hours per week'],
                                              [2, 'Employed, working 40 or more hours per week'],
                                              [3, 'Not employed, looking for work'],
                                              [4, 'Not employed, NOT looking for work'],
                                              [5, 'Retired'],
                                              [6, 'Disabled not able to work']],
                                     label='Which of the following categories best describes your employment status?',
                                     widget=widgets.RadioSelect)
    income = models.IntegerField(choices=[[1, '$0-$9,999'],
                                          [2, '$10,000-$24,999'],
                                          [3, '$25,000-$49,999'],
                                          [4, '$50,000-$74,999'],
                                          [5, '$75,000-$99,999'],
                                          [6, '$100,000-$149,999'],
                                          [7, '$150,000+'],
                                          [8, 'Prefer not to answer']],
                                 label='Which of the following best describes your personal income last year?',
                                 widget=widgets.RadioSelect)
    living = models.IntegerField(choices=[[1, 'Owned or being bought by you or someone else in your household'],
                                          [2, 'Rented for cash'],
                                          [3, 'Occupied without payment of cash rent']],
                                 label='Are your living quarters owned or being bought by you or someone in your household'
                                       ', rented for cash, or occupied without payment of cash rent?',
                                 widget=widgets.RadioSelect)
    family = models.IntegerField(choices=[[0, 'None'], [1, '1'], [2, '2'], [3, '3'], [4, '4'], [5, 'More than 4']],
                                 label='How many children are you parent or guardian for that live in your household'
                                       ' (age 17 or younger only)?')
    political = models.StringField(choices=['Republican', 'Democrat', 'Independent', 'Something else'],
                                   label='Generally speaking, do you usually think of yourself as a Republican, a '
                                         'Democrat, an Independent, or something else?')

    reasons = models.IntegerField(
        choices=[
            [1, 'I wanted to lower the risk of losing all my points'],
            [2, 'I wanted the charity to get the donation'],
            [3, 'I aimed to earn the most points for myself and then donate separately'],
            [4, 'I wanted to earn as many points as possible for myself, without worrying about the donation'],
            [5, 'I tried to reduce my risk of loss while still keeping the charity donation'],
            [6, 'I preferred not to have the donation made'],
            [7, 'I thought there was little chance of losing, so I did not invest much'],
            [8, 'I wanted to spend as few points as possible'],
            [9, 'I made my decision randomly or without a clear reason'],
            [10, 'Other (please specify):']
        ],
        label='Which of the following best describes why you made the investment decision you chose?',
        widget=widgets.RadioSelect,
        blank=True
    )

    other_reason = models.StringField(blank=True, label='')

    # ✅ Define shuffled reasons as a string field with a non-null default
    shuffled_reasons = models.StringField(blank=True, default='')

    def set_shuffled_reasons(self):
        if not self.shuffled_reasons:
            reasons = [
                [1, 'I wanted to lower the risk of losing all my points'],
                [2, 'I wanted the charity to get the donation'],
                [3, 'I aimed to earn the most points for myself and then donate separately'],
                [4, 'I wanted to earn as many points as possible for myself, without worrying about the donation'],
                [5, 'I tried to reduce my risk of loss while still keeping the charity donation'],
                [6, 'I preferred not to have the donation made'],
                [7, 'I thought there was little chance of losing, so I did not invest much'],
                [8, 'I wanted to spend as few points as possible'],
                [9, 'I made my decision randomly or without a clear reason']
            ]
            random.shuffle(reasons)
            reasons.append([10, 'Other (please specify):'])
            self.shuffled_reasons = json.dumps(reasons)

class Demographics(Page):
    form_model = 'player'
    form_fields = ['age', 'gender', 'marital_status', 'education',
                   'employment', 'income', 'living', 'family', 'political']

    @staticmethod
    def before_next_page(player, timeout_happened):
        player.set_shuffled_reasons()

class Additional(Page):
    form_model = 'player'
    form_fields = ['reasons', 'other_reason']

    @staticmethod
    def vars_for_template(player):
        return {'shuffled_reasons': json.loads(player.shuffled_reasons),
                'reasons_val': player.field_maybe_none('reasons')}

    @staticmethod
    def error_message(player, values):

        player.reasons = values['reasons']
        player.other_reason = values['other_reason']

        if values['reasons'] is None:
            return 'Please select a reason before proceeding.'
        if values['reasons'] == 10 and not values['other_reason']:
            return 'Please specify your reason in the open field.'

page_sequence = [Demographics, Additional]
