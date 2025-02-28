from otree.api import *
import random

doc = 'VASS After and Emotional How-felt extra'

class C(BaseConstants):
    NAME_IN_URL = 'vass_after_emotional_how_felt'
    PLAYERS_PER_GROUP = None
    NUM_ROUNDS = 1

class Subsession(BaseSubsession):
    def creating_session(subsession):
        print("DEBUG: creating_session has started.")
        for p in subsession.get_players():
            # For non-control participants, assign a random order:
            if p.participant.recall != 'control':
                order = random.SystemRandom().sample(['vass', 'emotional', 'how_felt'], 3)
                p.participant.vars['question_order'] = order
                p.participant.vars['current_index'] = 0
                print(f"DEBUG: Participant {p.id_in_session} → question_order = {order}")
            else:
                print(f"DEBUG: Participant {p.id_in_session} is 'control', no random order.")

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
    how_felt = models.LongStringField(blank=True)

# ----- Control Page (only the slider) -----
class ControlPage(Page):
    form_model = 'player'
    template_name = 'ControlPage.html'

    def get_form_fields(player: Player):
        return ['slider_stress_after']

    @staticmethod
    def is_displayed(player: Player):
        return player.participant.recall == 'control'

    def error_message(player: Player, values):
        if values.get('slider_stress_after') is None:
            return "Answer before continuing."
        return None

    @staticmethod
    def vars_for_template(player: Player):
        return {'slider_field_name': 'slider_stress_after'}

# ----- Random Question Page (one question per page) -----
class RandomQuestionPage(Page):
    form_model = 'player'
    template_name = 'RandomQuestionPage.html'

    def get_form_fields(player: Player):
        order = player.participant.vars.get('question_order')
        if order is None:
            # For non-control participants, randomize the order;
            # for control participants, use a fixed order.
            if player.participant.recall != 'control':
                order = random.SystemRandom().sample(['vass', 'emotional', 'how_felt'], 3)
            else:
                order = ['vass', 'emotional', 'how_felt']
            player.participant.vars['question_order'] = order
            player.participant.vars['current_index'] = 0

        index = player.participant.vars.get('current_index', 0)
        if index < len(order):
            qtype = order[index]
            if qtype == 'vass':
                return ['slider_stress_after']
            elif qtype == 'emotional':
                return ['emotional']
            elif qtype == 'how_felt':
                return ['how_felt']
        return []

    def error_message(player: Player, values):
        order = player.participant.vars.get('question_order', [])
        index = player.participant.vars.get('current_index', 0)
        if index < len(order):
            qtype = order[index]
            if qtype == 'vass':
                if values.get('slider_stress_after') is None:
                    return "Answer before continuing."
            elif qtype == 'how_felt':
                text = values.get('how_felt', '').strip()
                if text and len(text) < 10:
                    return 'Please provide a more detailed description if you choose to fill this field.'
        return None

    @staticmethod
    def is_displayed(player: Player):
        if player.participant.recall == 'control':
            return False

        order = player.participant.vars.get('question_order')
        if order is None:
            # For non-control participants, randomize the order;
            # for control participants, use a fixed order.
            if player.participant.recall != 'control':
                order = random.SystemRandom().sample(['vass', 'emotional', 'how_felt'], 3)
            else:
                order = ['vass', 'emotional', 'how_felt']
            player.participant.vars['question_order'] = order
            player.participant.vars['current_index'] = 0

        index = player.participant.vars.get('current_index', 0)
        return index < len(order)

    @staticmethod
    def vars_for_template(player: Player):
        order = player.participant.vars.get('question_order')
        if order is None:
            # For non-control participants, randomize the order;
            # for control participants, use a fixed order.
            if player.participant.recall != 'control':
                order = random.SystemRandom().sample(['vass', 'emotional', 'how_felt'], 3)
            else:
                order = ['vass', 'emotional', 'how_felt']
            player.participant.vars['question_order'] = order
            player.participant.vars['current_index'] = 0

        index = player.participant.vars.get('current_index', 0)
        qtype = order[index] if index < len(order) else ''

        return {
            'question_type': qtype,
            'reflection': getattr(player.participant, 'reflection', ''),
            'slider_field_name': 'slider_stress_after',
            'previous_how_felt': player.participant.vars.get('temp_how_felt', ''),
            'debug_order': order  # added for debugging purposes
        }

    @staticmethod
    def before_next_page(player: Player, timeout_happened):
        player.participant.vars['current_index'] = player.participant.vars.get('current_index', 0) + 1

page_sequence = [ControlPage, RandomQuestionPage, RandomQuestionPage, RandomQuestionPage]
