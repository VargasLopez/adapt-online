import pandas as pd
import json
from otree.api import *


doc = 'Collect location information prior to the EWE1 module'


class C(BaseConstants):
    NAME_IN_URL = 'ewe1_intro'
    PLAYERS_PER_GROUP = None
    NUM_ROUNDS = 1


df = pd.read_excel('united-states.xlsx', dtype=str)
df.columns = ['FIPS', 'Geographic Area']
df['State'] = df['Geographic Area'].where(df['FIPS'].str.len() == 2)
df['State'] = df['State'].ffill()
df_counties = df[df['FIPS'].str.len() == 5].copy()
states = sorted(df['State'].dropna().unique())
counties_by_state = df_counties.groupby('State')['Geographic Area'].apply(list).to_dict()


class Subsession(BaseSubsession):
    pass


class Group(BaseGroup):
    pass


class Player(BasePlayer):
    location_1 = models.StringField(choices=states, blank=True, label='In what state do you live?')
    location_2 = models.StringField(blank=True)
    location_3 = models.IntegerField(
        label='How many years have you lived there?',
        choices=[
            [1, 'Less than 1 year'],
            [2, '1-2 years'],
            [3, '3-5 years'],
            [4, '6-10 years'],
            [5, '11-20 years'],
            [6, 'More than 20 years'],
        ],
        blank=True,
    )


class location(Page):
    form_model = 'player'
    form_fields = ['location_1', 'location_2']

    @staticmethod
    def error_message(player: Player, values):
        if not values['location_1'] or not values['location_2']:
            return 'Please select both a <b>State</b> and a <b>County</b> before continuing.'

    @staticmethod
    def vars_for_template(player: Player):
        return {
            'counties_by_state_json': json.dumps(counties_by_state, ensure_ascii=False)
        }


class howlong(Page):
    form_model = 'player'
    form_fields = ['location_3']

    @staticmethod
    def error_message(player: Player, values):
        if not values['location_3']:
            return 'Please choose an option before continuing.'


page_sequence = [location, howlong]