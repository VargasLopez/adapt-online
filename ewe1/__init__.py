import pandas as pd
import json
from otree.api import *

doc = 'Location and Extreme weather event experience 1'

class C(BaseConstants):
    NAME_IN_URL = 'ewe1'
    PLAYERS_PER_GROUP = None
    NUM_ROUNDS = 1

df = pd.read_excel("united-states.xlsx", dtype=str)
df.columns = ["FIPS", "Geographic Area"]
df["State"] = df["Geographic Area"].where(df["FIPS"].str.len() == 2)
df["State"] = df["State"].ffill()
df_counties = df[df["FIPS"].str.len() == 5].copy()
states = sorted(df["State"].dropna().unique())
counties_by_state = df_counties.groupby("State")["Geographic Area"].apply(list).to_dict()

class Subsession(BaseSubsession):
    pass

class Group(BaseGroup):
    pass

class Player(BasePlayer):
    location_1 = models.StringField(choices=states, blank=True, label="In what state do you live?")
    location_2 = models.StringField(blank=True)
    location_3 = models.IntegerField(label="How many years have you lived there?",
                                     choices=[[1, 'Less than 1 year'],
                                              [2, '1-2 years'],
                                              [3, '3-5 years'],
                                              [4, '6-10 years'],
                                              [5, '11-20 years'],
                                              [6, 'More than 20 years']],
                                     blank=True)

    # 6 impacts x 4 checkboxes each => 24 BooleanFields
    q1_1 = models.BooleanField(blank=True, initial=False)
    q1_2 = models.BooleanField(blank=True, initial=False)
    q1_3 = models.BooleanField(blank=True, initial=False)
    q1_4 = models.BooleanField(blank=True, initial=False)

    q2_1 = models.BooleanField(blank=True, initial=False)
    q2_2 = models.BooleanField(blank=True, initial=False)
    q2_3 = models.BooleanField(blank=True, initial=False)
    q2_4 = models.BooleanField(blank=True, initial=False)

    q3_1 = models.BooleanField(blank=True, initial=False)
    q3_2 = models.BooleanField(blank=True, initial=False)
    q3_3 = models.BooleanField(blank=True, initial=False)
    q3_4 = models.BooleanField(blank=True, initial=False)

    q4_1 = models.BooleanField(blank=True, initial=False)
    q4_2 = models.BooleanField(blank=True, initial=False)
    q4_3 = models.BooleanField(blank=True, initial=False)
    q4_4 = models.BooleanField(blank=True, initial=False)

    q5_1 = models.BooleanField(blank=True, initial=False)
    q5_2 = models.BooleanField(blank=True, initial=False)
    q5_3 = models.BooleanField(blank=True, initial=False)
    q5_4 = models.BooleanField(blank=True, initial=False)

    q6_1 = models.BooleanField(blank=True, initial=False)
    q6_2 = models.BooleanField(blank=True, initial=False)
    q6_3 = models.BooleanField(blank=True, initial=False)
    q6_4 = models.BooleanField(blank=True, initial=False)


class location(Page):
    form_model = "player"
    form_fields = ["location_1", "location_2"]

    def error_message(self, values):
        if not values['location_1'] or not values['location_2']:
            return "Please select both a <b>State</b> and a <b>County</b> before continuing."

    def vars_for_template(self):
        return {
            "counties_by_state_json": json.dumps(counties_by_state, ensure_ascii=False)
        }

class howlong(Page):
    form_model = "player"
    form_fields = ["location_3"]

    def error_message(self, values):
        if not values['location_3']:
            return "Please choose an option before continuing."

class EWEfirst(Page):
    form_model = "player"
    form_fields = [
        'q1_1','q1_2','q1_3','q1_4',
        'q2_1','q2_2','q2_3','q2_4',
        'q3_1','q3_2','q3_3','q3_4',
        'q4_1','q4_2','q4_3','q4_4',
        'q5_1','q5_2','q5_3','q5_4',
        'q6_1','q6_2','q6_3','q6_4'
    ]

    def error_message(player: Player, values):
        for field_name in EWEfirst.form_fields:
            setattr(player, field_name, values[field_name])

        for i in range(1, 7):
            if not (values[f'q{i}_1'] or values[f'q{i}_2'] or values[f'q{i}_3'] or values[f'q{i}_4']):
                return "Please answer <b>each</b> row before continuing."

    def vars_for_template(player: Player):
        return dict(player=player)

page_sequence = [location, howlong, EWEfirst]