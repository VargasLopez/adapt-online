import json
import os
from types import SimpleNamespace
from urllib import parse as urllib_parse, request as urllib_request

_DEFAULT_RECAPTCHA_SITE_KEY = '6LdU99krAAAAACN4h2y7qbRcv_VjRZStDKnYdkf7'
_DEFAULT_RECAPTCHA_SECRET_KEY = '6LdU99krAAAAAFEC5E2IQMDjz3dDnqsf2ZBqydSZ'

try:
    from django.conf import settings as django_settings
except ModuleNotFoundError:
    settings = SimpleNamespace(
        RECAPTCHA_SITE_KEY=os.environ.get('RECAPTCHA_SITE_KEY', ''),
        RECAPTCHA_SECRET_KEY=os.environ.get('RECAPTCHA_SECRET_KEY', ''),
        _DEFAULT_RECAPTCHA_SITE_KEY=_DEFAULT_RECAPTCHA_SITE_KEY,
        _DEFAULT_RECAPTCHA_SECRET_KEY=_DEFAULT_RECAPTCHA_SECRET_KEY,
    )
else:
    settings = django_settings

try:
    from django.core.exceptions import ImproperlyConfigured as DjangoImproperlyConfigured
except ModuleNotFoundError:
    class ImproperlyConfigured(Exception):
        """Fallback ImproperlyConfigured when Django isn't installed."""

        pass
else:
    ImproperlyConfigured = DjangoImproperlyConfigured
from otree.api import *

c = cu

doc = 'Informed consent letter'

class C(BaseConstants):
    NAME_IN_URL = 'consent'
    PLAYERS_PER_GROUP = None
    NUM_ROUNDS = 1

class Subsession(BaseSubsession):
    pass

class Group(BaseGroup):
    pass

class Player(BasePlayer):
    consent = models.BooleanField(choices=[[True, 'Accept'], [False, "I don't accept"]],
                                  label='By selecting "Accept", you confirm that you have read the above information, '
                                        'understand the terms of your participation in this study, meet the '
                                        'eligibility criteria (i.e., you are 18 years or older, a US resident, '
                                        'and fluent in English), and agree to the outlined payment conditions. ')
    is_mobile = models.BooleanField()
    captcha_response = models.StringField(blank=True, label='reCAPTCHA response token')
    captcha_verified = models.BooleanField(initial=False)
    captcha_verification_data = models.LongStringField(blank=True)


def _get_recaptcha_setting(primary_attr: str, default_attr: str) -> str:
    try:
        value = getattr(settings, primary_attr, '')
    except ImproperlyConfigured:
        value = ''

    if value:
        return value

    try:
        fallback = getattr(settings, default_attr, '')
    except ImproperlyConfigured:
        fallback = ''

    if fallback:
        return fallback

    if default_attr == '_DEFAULT_RECAPTCHA_SITE_KEY':
        return _DEFAULT_RECAPTCHA_SITE_KEY
    if default_attr == '_DEFAULT_RECAPTCHA_SECRET_KEY':
        return _DEFAULT_RECAPTCHA_SECRET_KEY

    return ''

class Informed_Consent(Page):
    form_model = 'player'
    form_fields = ['consent', 'is_mobile']

    @staticmethod
    def before_next_page(player: Player, timeout_happened):
        participant = player.participant
        participant.consent = player.consent

    def error_message(player: Player, values):
        if values['is_mobile']:
            return "Sorry, this experiment does not allow mobile browsers."

class No_Consent(Page):
    @staticmethod
    def is_displayed(player: Player):
        return player.consent == 0

    @staticmethod
    def app_after_this_page(player: Player, upcoming_apps):
        if player.consent:
            return upcoming_apps[-1]

class Captcha(Page):
    form_model = 'player'
    form_fields = ['captcha_response']


    @staticmethod
    def vars_for_template(player: Player):
        site_key = _get_recaptcha_setting('RECAPTCHA_SITE_KEY', '_DEFAULT_RECAPTCHA_SITE_KEY')
        return {
            'recaptcha_site_key': site_key,
        }

    @staticmethod
    def is_displayed(player: Player):
        return bool(player.consent)

    @staticmethod
    def error_message(player: Player, values):
        token = (values.get('captcha_response') or '').strip()
        if not token:
            player.captcha_verified = False
            player.captcha_verification_data = ''
            return "Please complete the reCAPTCHA verification."

        site_key = _get_recaptcha_setting('RECAPTCHA_SITE_KEY', '_DEFAULT_RECAPTCHA_SITE_KEY')

        if not site_key:
            player.captcha_verified = False
            player.captcha_verification_data = ''
            return "reCAPTCHA verification is not configured."

        secret_key = _get_recaptcha_setting('RECAPTCHA_SECRET_KEY', '_DEFAULT_RECAPTCHA_SECRET_KEY')

        if not secret_key:
            player.captcha_verified = False
            player.captcha_verification_data = ''
            return "reCAPTCHA verification is not configured."

        payload = urllib_parse.urlencode({
            'secret': secret_key,
            'response': token,
        }).encode()

        request = urllib_request.Request('https://www.google.com/recaptcha/api/siteverify', data=payload)

        try:
            with urllib_request.urlopen(request, timeout=10) as response:
                verification = json.loads(response.read().decode())
        except Exception:
            player.captcha_verified = False
            player.captcha_verification_data = ''
            return "Unable to verify reCAPTCHA. Please try again."

        player.captcha_verification_data = json.dumps(verification)
        if not verification.get('success'):
            player.captcha_verified = False
            return "reCAPTCHA verification failed. Please try again."

        player.captcha_verified = True


page_sequence = [Informed_Consent, Captcha, No_Consent]
