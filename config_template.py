"""
Configuration Template for Telegram Checker Bot
Copy the values below and update them in eleosvan.py
"""

# ==================== STEP 1: GET YOUR BOT TOKEN ====================
# 1. Open Telegram and search for @BotFather
# 2. Send /newbot command
# 3. Follow the instructions to create your bot
# 4. Copy the token you receive and paste it below

BOT_TOKEN = "1234567890:ABCdefGHIjklMNOpqrsTUVwxyz-1234567890"  # Example format


# ==================== STEP 2: GET YOUR USER ID ====================
# 1. Open Telegram and search for @userinfobot
# 2. Start a chat with it
# 3. It will send you your user ID
# 4. Copy your user ID

YOUR_USER_ID = 123456789  # Example: Your Telegram user ID


# ==================== STEP 3: CONFIGURE AUTHORIZATION ====================
# Option A: Allow everyone (leave empty)
AUTHORIZED_USERS = []

# Option B: Only allow specific users (recommended)
# AUTHORIZED_USERS = [123456789, 987654321]  # Add your user IDs here


# ==================== STEP 4: SET ADMIN USERS ====================
# Admins have special privileges (optional)
ADMIN_USERS = []  # Example: [123456789]


# ==================== STEP 5: UPDATE COOKIES ====================
# You need to get fresh cookies from the target website
# 
# How to get cookies:
# 1. Open the website in your browser
# 2. Login to your account
# 3. Press F12 to open Developer Tools
# 4. Go to: Application → Cookies → Select the website
# 5. Copy all cookies as a single string
# 6. Paste them below (replace the existing COOKIE_STRING in eleosvan.py)

# Example cookie format (this is just an example, use your own):
COOKIE_STRING = "cookie1=value1; cookie2=value2; cookie3=value3"


# ==================== FINAL STEP: UPDATE eleosvan.py ====================
# Now open eleosvan.py and update these values:
# 
# Line 18: BOT_TOKEN = "your_token_here"
# Line 21: AUTHORIZED_USERS = [your_user_id]
# Line 24: ADMIN_USERS = [your_user_id]
# Line 31: COOKIE_STRING = "your_cookies_here"
#
# Then run: python eleosvan.py
