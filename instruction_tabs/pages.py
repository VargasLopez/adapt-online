from otree.api import Currency as c, currency_range
from ._builtin import Page, WaitPage
from .models import Constants

class MyPage(Page):
    @staticmethod
    def live_method(player, data):
        if data == 'clicked-button-a':
            player.button_clicks_a += 1
        if data == 'clicked-button-b':
            player.button_clicks_b += 1

page_sequence = [MyPage]
