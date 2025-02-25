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

# ✅ DEBUG: Print the dictionary to verify it is correctly formatted
# print("🔍 DEBUG: counties_by_state JSON")
# print(json.dumps(counties_by_state, indent=2))

class Subsession(BaseSubsession):
    pass

class Group(BaseGroup):
    pass

class Player(BasePlayer):
    location_1 = models.StringField(choices=states, label="In what state do you live?")
    location_2 = models.StringField(label="In which county of this state do you live?")

    # Add missing fields for extreme weather impacts
    q1 = models.IntegerField(label="Floods (causing property damage)", choices=[1, 2, 3, 4], widget=widgets.RadioSelect)
    q2 = models.IntegerField(label="Health impacts from heat waves (dehydration, heat stroke, etc.)", choices=[1, 2, 3, 4], widget=widgets.RadioSelect)
    q3 = models.IntegerField(label="Health impacts from cold temperatures (frost bite, etc.)", choices=[1, 2, 3, 4], widget=widgets.RadioSelect)
    q4 = models.IntegerField(label="Severe winds (causing property damage or injuries)", choices=[1, 2, 3, 4], widget=widgets.RadioSelect)
    q5 = models.IntegerField(label="Droughts", choices=[1, 2, 3, 4], widget=widgets.RadioSelect)
    q6 = models.IntegerField(label="Wildfires", choices=[1, 2, 3, 4], widget=widgets.RadioSelect)

# PAGES
class location(Page):
    form_model = "player"
    form_fields = ["location_1", "location_2"]

    # Pass counties dictionary as properly formatted JSON
    def vars_for_template(self):
        return {"counties_by_state_json": json.dumps(counties_by_state, ensure_ascii=False)}

class EWEfirst(Page):
    form_model = "player"
    form_fields = ["q1", "q2", "q3", "q4", "q5", "q6"]

page_sequence = [location, EWEfirst]
