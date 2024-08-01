SESSION_CONFIG_DEFAULTS = dict(real_world_currency_per_point=0.01, participation_fee=1.3)
SESSION_CONFIGS = [
    dict(name='prolific_first',
         num_demo_participants=20,
         app_sequence=['consent', 'instruction_tabs', 'comp_test', 'charity_recall',
                       'main_task', 'panas', 'risktime', 'ewe1', 'ewe2', 'ewe3',
                       'charity_know', 'demographics', 'payment_info'],
         completionlink='https://app.prolific.com/submissions/complete?cc=C43R0RNG',
         ),
]
LANGUAGE_CODE = 'en'
REAL_WORLD_CURRENCY_CODE = 'USD'
USE_POINTS = False
DEMO_PAGE_INTRO_HTML = ''
PARTICIPANT_FIELDS = ['consent', 'charity', 'recall',
                      'first_dec', 'use_a', 'use_b', 'use', 'hit',
                      'bonus', 'bonus_a', 'bonus_b', 'bonus_c']
SESSION_FIELDS = []
ROOMS = [
    dict(
        name='luh_lab',
        display_name='Umweltverhalten Lab'
    )
]

ADMIN_USERNAME = "umweltverhalten_us1"
# for security, best to set admin password in an environment variable
ADMIN_PASSWORD = "toenterthesession92147"

SECRET_KEY = 'secretpassagekeytoaccessexperiment'

# if an app is included in SESSION_CONFIGS, you don't need to list it here
INSTALLED_APPS = ['otree']
