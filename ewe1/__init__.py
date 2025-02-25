import pandas as pd
import json
from otree.api import *

doc = 'Extreme weather event experience 1'


class C(BaseConstants):
    NAME_IN_URL = 'ewe1'
    PLAYERS_PER_GROUP = None
    NUM_ROUNDS = 1


# Load Excel file
df = pd.read_excel("united-states.xlsx", dtype=str)

# Rename columns for clarity
df.columns = ["FIPS", "Geographic Area"]

# Separate states from counties
df["State"] = df["Geographic Area"].where(df["FIPS"].str.len() == 2)  # State codes are 2 digits
df["State"] = df["State"].ffill()  # Fill down state names

# Filter out state rows (keep only county rows)
df_counties = df[df["FIPS"].str.len() == 5].copy()  # County codes are 5 digits

# Extract unique states
states = sorted(df["State"].dropna().unique())

# Create dictionary mapping states to counties
counties_by_state = df_counties.groupby("State")["Geographic Area"].apply(list).to_dict()


class Subsession(BaseSubsession):
    pass


class Group(BaseGroup):
    pass


class Player(BasePlayer):
    # Allow blanks so we can do a custom error_message instead of the default
    location_1 = models.StringField(
        choices=states,
        label="In what state do you live?",
        blank=True
    )
    location_2 = models.StringField(
        label="In which county of this state do you live?",
        blank=True
    )

    # Other fields
    q1 = models.IntegerField(label="Floods (causing property damage)", choices=[1, 2, 3, 4], widget=widgets.RadioSelect)
    q2 = models.IntegerField(label="Health impacts from heat waves (dehydration, heat stroke, etc.)",
                             choices=[1, 2, 3, 4], widget=widgets.RadioSelect)
    q3 = models.IntegerField(label="Health impacts from cold temperatures (frost bite, etc.)", choices=[1, 2, 3, 4],
                             widget=widgets.RadioSelect)
    q4 = models.IntegerField(label="Severe winds (causing property damage or injuries)", choices=[1, 2, 3, 4],
                             widget=widgets.RadioSelect)
    q5 = models.IntegerField(label="Droughts", choices=[1, 2, 3, 4], widget=widgets.RadioSelect)
    q6 = models.IntegerField(label="Wildfires", choices=[1, 2, 3, 4], widget=widgets.RadioSelect)


# PAGES
class location(Page):
    form_model = "player"
    form_fields = ["location_1", "location_2"]

    # ---- Custom error message instead of default "required" ----
    def error_message(self, values):
        # If you'd like a single combined message:
        if not values['location_1'] or not values['location_2']:
            return "Please select both a State and a County before continuing."

        # errors = {}
        # if not values['location_1']:
        #     errors['location_1'] = "Please choose your State."
        # if not values['location_2']:
        #     errors['location_2'] = "Please choose your County."
        # if errors:
        #     return errors

    def vars_for_template(self):
        # Pass the dictionary of counties for dynamic population in the template
        return {
            "counties_by_state_json": json.dumps(counties_by_state, ensure_ascii=False)
        }


class EWEfirst(Page):
    form_model = "player"
    form_fields = ["q1", "q2", "q3", "q4", "q5", "q6"]


page_sequence = [location, EWEfirst]
