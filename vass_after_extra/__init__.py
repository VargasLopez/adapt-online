from otree.api import *
import json
import random

doc = 'VASS After and How-felt extra'

class C(BaseConstants):
    NAME_IN_URL = 'vass_after_how_felt'
    PLAYERS_PER_GROUP = None
    NUM_ROUNDS = 1

class Subsession(BaseSubsession):
    def creating_session(subsession):
        for p in subsession.get_players():
            order = random.SystemRandom().sample(['vass', 'how_felt'], 2)
            p.participant.vars['question_order'] = order
            p.participant.vars['current_index'] = 0
            p.seen_order = ",".join(order)

class Group(BaseGroup):
    pass

class Player(BasePlayer):
    slider_stress_after = models.IntegerField(
        min=0,
        max=100,
        blank=True
    )
    how_felt = models.LongStringField(blank=True)
    # New field to store the order the participant actually saw.
    seen_order = models.StringField(blank=True, default='')
    task_difficulty = models.IntegerField(blank=True)

class RandomQuestionPage(Page):
    form_model = 'player'
    template_name = 'RandomQuestionPage.html'

    def get_form_fields(player: Player):
        order = player.participant.vars.get('question_order')
        if order is None:
            order = random.SystemRandom().sample(['vass', 'how_felt'], 2)
            player.participant.vars['question_order'] = order
            player.participant.vars['current_index'] = 0
            player.seen_order = ",".join(order)

        index = player.participant.vars.get('current_index', 0)
        if index < len(order):
            qtype = order[index]
            if qtype == 'vass':
                return ['slider_stress_after']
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
                player.participant.vars['temp_how_felt'] = text
                if len(text) < 70:
                    return 'Write at least 70 characters before proceeding.'
        return None

    @staticmethod
    def is_displayed(player: Player):
        order = player.participant.vars.get('question_order')
        if order is None:
            order = random.SystemRandom().sample(['vass', 'how_felt'], 2)
            player.participant.vars['question_order'] = order
            player.participant.vars['current_index'] = 0
            player.seen_order = ",".join(order)

        index = player.participant.vars.get('current_index', 0)
        return index < len(order)

    @staticmethod
    def vars_for_template(player: Player):
        order = player.participant.vars.get('question_order')
        if order is None:
            order = random.SystemRandom().sample(['vass', 'how_felt'], 2)
            player.participant.vars['question_order'] = order
            player.participant.vars['current_index'] = 0
            player.seen_order = ",".join(order)

        index = player.participant.vars.get('current_index', 0)
        qtype = order[index] if index < len(order) else ''

        return {
            'question_type': qtype,
            'reflection': getattr(player.participant, 'reflection', ''),
            'slider_field_name': 'slider_stress_after',
            'previous_how_felt': player.participant.vars.get('temp_how_felt', ''),
            # Pass the seen_order from the Player model (stored in the database)
            'seen_order': player.seen_order
        }

    @staticmethod
    def before_next_page(player: Player, timeout_happened):
        player.participant.vars['current_index'] = player.participant.vars.get('current_index', 0) + 1

class TaskDifficulty(Page):
    form_model = 'player'
    form_fields = ['task_difficulty']
    template_name = 'TaskDifficulty.html'

    @staticmethod
    def vars_for_template(player: Player):
        existing_value = player.field_maybe_none('task_difficulty')
        return {
            'existingValue': existing_value,
            'existingValueJs': 'null' if existing_value is None else json.dumps(existing_value),
        }


page_sequence = [RandomQuestionPage, RandomQuestionPage, TaskDifficulty]
