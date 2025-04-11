SESSION_CONFIG_DEFAULTS = dict(real_world_currency_per_point=0.01, participation_fee=2.0)
SESSION_CONFIGS = [
    dict(name='online',
         num_demo_participants=150,
         app_sequence=['consent', 'ewe1', 'ewe2', 'ewe3', 'instruction_tabs', 'comp_test',
                       'vass_before', 'charity_recall', 'main_task', 'vass_after_extra', 'stai_panas_combined',
                       'demographics', 'payment_info'],
         completionlink='https://app.prolific.com/submissions/complete?cc=C19PCRSV',
         ),
]
LANGUAGE_CODE = 'en'
REAL_WORLD_CURRENCY_CODE = 'USD'
USE_POINTS = False
DEMO_PAGE_INTRO_HTML = ''
PARTICIPANT_FIELDS = ['consent', 'charity', 'recall', 'reflection',
                      'first_dec', 'use_a', 'use_b', 'use', 'hit',
                      'bonus', 'bonus_a', 'bonus_b', 'bonus_c',
                      'event_occurs', 'loss_occurred']
SESSION_FIELDS = []
ROOMS = [
    dict(
        name='luh_lab',
        display_name='Umweltverhalten Lab'
    )
]

ADMIN_USERNAME = "umweltverhalten"
# for security, best to set admin password in an environment variable
ADMIN_PASSWORD = "howdidyouknowthepassswordjajaja21514"

SECRET_KEY = 'secretpassagekeytoaccessexperiment'

# if an app is included in SESSION_CONFIGS, you don't need to list it here
INSTALLED_APPS = ['otree']
