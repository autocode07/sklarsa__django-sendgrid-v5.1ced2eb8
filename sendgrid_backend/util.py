from typing import Any, Dict

import sendgrid
from django.conf import settings
from sendgrid.helpers.mail import Personalization

SENDGRID_VERSION = sendgrid.__version__

SENDGRID_5 = SENDGRID_VERSION < "6"
SENDGRID_6 = SENDGRID_VERSION >= "6"


def get_django_setting(setting_str, default=None):
    """
    If the django setting exists and is set, returns the value.  Otherwise returns None.
    """
    if hasattr(settings, setting_str):
        return getattr(settings, setting_str, default)
    return default


def dict_to_personalization(data: Dict[Any, Any]) -> Personalization:
    """
    Reverses Sendgrid's Personalization.get() method to create a Personalization
    object from its emitted data structure (in the form of a Dict)
    """
    personalization = Personalization()
    
    # Handle 'to' recipients
    if 'to' in data:
        for to_data in data['to']:
            if isinstance(to_data, dict):
                email = to_data.get('email')
                name = to_data.get('name')
                if email:
                    personalization.add_to(sendgrid.helpers.mail.Email(email, name))
            else:
                personalization.add_to(sendgrid.helpers.mail.Email(to_data))
    
    # Handle 'cc' recipients
    if 'cc' in data:
        for cc_data in data['cc']:
            if isinstance(cc_data, dict):
                email = cc_data.get('email')
                name = cc_data.get('name')
                if email:
                    personalization.add_cc(sendgrid.helpers.mail.Email(email, name))
            else:
                personalization.add_cc(sendgrid.helpers.mail.Email(cc_data))
    
    # Handle 'bcc' recipients
    if 'bcc' in data:
        for bcc_data in data['bcc']:
            if isinstance(bcc_data, dict):
                email = bcc_data.get('email')
                name = bcc_data.get('name')
                if email:
                    personalization.add_bcc(sendgrid.helpers.mail.Email(email, name))
            else:
                personalization.add_bcc(sendgrid.helpers.mail.Email(bcc_data))
    
    # Handle subject
    if 'subject' in data:
        personalization.subject = data['subject']
    
    # Handle headers
    if 'headers' in data:
        for key, value in data['headers'].items():
            personalization.add_header(sendgrid.helpers.mail.Header(key, value))
    
    # Handle substitutions
    if 'substitutions' in data:
        for key, value in data['substitutions'].items():
            personalization.add_substitution(sendgrid.helpers.mail.Substitution(key, value))
    
    # Handle custom args
    if 'custom_args' in data:
        for key, value in data['custom_args'].items():
            personalization.add_custom_arg(sendgrid.helpers.mail.CustomArg(key, value))
    
    # Handle send_at
    if 'send_at' in data:
        personalization.send_at = data['send_at']
    
    return personalization
