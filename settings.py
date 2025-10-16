import os


SESSION_CONFIG_DEFAULTS = dict(real_world_currency_per_point=0.01, participation_fee=2.0)
SESSION_CONFIGS = [
    dict(name='online',
         num_demo_participants=150,
         app_sequence=['consent', 'ewe1_intro', 'stai', 'ewe1', 'ewe2', 'ewe3', 'instruction_tabs', 'comp_test',
                       'vass_before', 'charity_recall', 'main_task', 'vass_after_extra',
                       'demographics', 'payment_info'],
         completionlink='https://app.prolific.com/submissions/complete?cc=CVHCMQ4C',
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

# Google provides public testing credentials for reCAPTCHA v2 so that the widget
# renders during development without requiring project-specific keys.
_DEFAULT_RECAPTCHA_SITE_KEY = '6LdU99krAAAAACN4h2y7qbRcv_VjRZStDKnYdkf7'
_DEFAULT_RECAPTCHA_SECRET_KEY = '6LdU99krAAAAAFEC5E2IQMDjz3dDnqsf2ZBqydSZ'

_env_site_key = os.environ.get('RECAPTCHA_SITE_KEY', '').strip()
_env_secret_key = os.environ.get('RECAPTCHA_SECRET_KEY', '').strip()

RECAPTCHA_SITE_KEY = _env_site_key or _DEFAULT_RECAPTCHA_SITE_KEY
RECAPTCHA_SECRET_KEY = _env_secret_key or _DEFAULT_RECAPTCHA_SECRET_KEY