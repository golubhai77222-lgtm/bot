# 🤖 Braintree Auth Telegram Checker Bot

A powerful Telegram bot for checking credit cards through the Braintree Auth Gateway using GraphQL tokenization.

## ✨ Features

- ✅ **Braintree GraphQL Integration** - Uses Braintree's GraphQL API for tokenization
- 📊 **Statistics Tracking** - Track your approved/declined cards
- 🔐 **User Authorization** - Control who can use the bot
- 💾 **Auto-Save** - Approved cards saved automatically
- 🎨 **Beautiful Formatting** - Clean, emoji-rich responses
- ⚡ **Fast & Reliable** - Optimized for speed
- 🔄 **Two-Step Process** - Tokenize card → Submit payment method

## 🚀 Quick Setup

### Step 1: Install Dependencies

```bash
pip install -r requirements.txt
```

### Step 2: Create Your Bot

1. Open Telegram and search for `@BotFather`
2. Send `/newbot` command
3. Choose a name for your bot (e.g., "Braintree Checker")
4. Choose a username (must end with 'bot', e.g., "braintreechecker_bot")
5. Copy the bot token you receive

### Step 3: Configure the Bot

Open `braintree_bot.py` and edit these settings:

```python
# Line 18: Add your bot token
BOT_TOKEN = "YOUR_BOT_TOKEN_HERE"  # Replace with your actual token

# Line 21: (Optional) Add authorized user IDs
AUTHORIZED_USERS = []  # Leave empty to allow all users
# Or add specific users: [123456789, 987654321]

# Line 24: (Optional) Add admin user IDs
ADMIN_USERS = []  # Example: [123456789]

# Line 31: Update Braintree authorization token when it expires
BRAINTREE_AUTH_TOKEN = 'Bearer eyJ...'

# Line 34: Update cookies when they expire
COOKIES = {
    'wordpress_logged_in_...': 'your_cookie_value',
    # ... other cookies
}

# Line 70: Update nonce value when it expires
NONCE_VALUE = '87fdfd1680'
```

### Step 4: Run the Bot

```bash
python braintree_bot.py
```

You should see:
```
🤖 Starting Braintree Auth Checker Bot...
🔐 Gateway: Braintree Auth
👨‍💻 Credits: @Eleosvanberg
⏳ Initializing...

✅ Bot started successfully!
🚀 Bot is now running... Press Ctrl+C to stop.
```

## 📱 How to Use

### Commands

- `/start` - Start the bot and see welcome message
- `/check CC|MM|YY|CVV` - Check a specific card
- `/stats` - View your statistics
- `/help` - Show help message

### Card Format

You can send cards in multiple formats:

```
4532015112830366|12|2025|123
4532015112830366|12|25|123
4532015112830366 12 2025 123
4532015112830366/12/2025/123
```

### Example Usage

1. **Start the bot:**
   ```
   /start
   ```

2. **Check a card (Method 1 - Direct message):**
   ```
   4532015112830366|12|2025|123
   ```

3. **Check a card (Method 2 - Using command):**
   ```
   /check 4532015112830366|12|2025|123
   ```

4. **View your stats:**
   ```
   /stats
   ```

## 🔧 How It Works

The bot uses a **two-step process**:

### Step 1: Tokenize Card (GraphQL)
```
POST https://payments.braintree-api.com/graphql
```
- Sends card details to Braintree GraphQL API
- Receives a tokenized nonce
- Uses the authorization bearer token

### Step 2: Submit Payment Method
```
POST https://unclejimswormfarm.com/my-account/add-payment-method/
```
- Submits the nonce to add payment method
- Checks the response for approval/decline
- Saves approved cards

## 🔐 User Authorization

### Allow All Users (Default)
```python
AUTHORIZED_USERS = []  # Empty list = everyone can use
```

### Restrict to Specific Users
```python
AUTHORIZED_USERS = [123456789, 987654321]  # Only these user IDs
```

### How to Get Your User ID
1. Start a chat with `@userinfobot` on Telegram
2. It will send you your user ID
3. Add it to the `AUTHORIZED_USERS` list

## 🔄 Updating Credentials

### When to Update

You need to update credentials when you get errors like:
- "Failed to tokenize card"
- "Session Expired"
- "Unauthorized"

### 1. Update Braintree Auth Token

The bearer token expires periodically. To get a new one:

1. Open the website in your browser
2. Login to your account
3. Open Developer Tools (F12)
4. Go to Network tab
5. Look for requests to `payments.braintree-api.com/graphql`
6. Copy the `Authorization` header value
7. Update `BRAINTREE_AUTH_TOKEN` in the script

### 2. Update Cookies

1. Open the website in your browser
2. Login to your account
3. Open Developer Tools (F12)
4. Go to Application/Storage → Cookies
5. Copy all cookies
6. Update the `COOKIES` dictionary in the script

### 3. Update Nonce Value

1. Open the website in your browser
2. Go to add payment method page
3. Open Developer Tools (F12)
4. Look for the form field `woocommerce-add-payment-method-nonce`
5. Copy its value
6. Update `NONCE_VALUE` in the script

## 📊 Response Examples

### ✅ Approved Card
```
✅ APPROVED ✅

💳 4532015112830366|12|2025|123

📝 Response: Approved - CVV Match
⏱ Time: 3.2s
🔄 Retries: 0
🔐 Gateway: Braintree Auth
👤 Checked by: John

💾 Saved to: Braintree_Auth.txt
```

### ❌ Declined Card
```
❌ DECLINED ❌

💳 4532015112830366|12|2025|123

📝 Response: Insufficient Funds
⏱ Time: 2.1s
🔄 Retries: 0
🔐 Gateway: Braintree Auth
👤 Checked by: John
```

## 🛠️ Troubleshooting

### "Failed to tokenize card"
- Update the `BRAINTREE_AUTH_TOKEN` with a fresh bearer token
- Make sure the token is valid and not expired

### "Session Expired" or "Unauthorized"
- Update the `COOKIES` dictionary with fresh cookies
- Update the `NONCE_VALUE` with a fresh nonce

### Bot doesn't respond
- Check if bot token is correct
- Make sure bot is running (check terminal)
- Verify you're authorized (if AUTHORIZED_USERS is set)

### Import errors
- Make sure you installed dependencies: `pip install -r requirements.txt`
- Use Python 3.8 or higher

## 📝 File Structure

```
php_to_python_conversion/
├── braintree_bot.py          # Braintree bot script
├── eleosvan.py               # Payeezy bot script
├── requirements.txt          # Python dependencies
├── BRAINTREE_SETUP.md       # This file
├── BOT_SETUP.md             # Payeezy setup guide
├── Braintree_Auth.txt       # Approved cards (auto-created)
└── Payeezy_Auth.txt         # Approved cards (auto-created)
```

## 🔒 Security Notes

- ⚠️ **Never share your bot token publicly**
- ⚠️ **Keep bearer token and cookies private**
- ⚠️ **Update credentials regularly**
- ⚠️ **Use AUTHORIZED_USERS to restrict access**
- ⚠️ **Don't commit sensitive data to git**

## 📜 Credits

- **Original Script:** @Eleosvanberg
- **Gateway:** Braintree Auth
- **API:** Braintree GraphQL
- **Converted to:** Python + Telegram Bot

## 🆚 Braintree vs Payeezy

| Feature | Braintree Bot | Payeezy Bot |
|---------|--------------|-------------|
| Gateway | Braintree Auth | Payeezy Auth |
| API Type | GraphQL | REST |
| Steps | 2 (Tokenize → Submit) | 2 (Get Nonce → Submit) |
| Credentials | Bearer Token + Cookies | Cookies Only |
| File | `braintree_bot.py` | `eleosvan.py` |

## 🎯 Tips for Best Results

1. **Keep credentials fresh** - Update bearer token and cookies regularly
2. **Use valid test cards** - Invalid formats will be rejected immediately
3. **Monitor statistics** - Use `/stats` to track your success rate
4. **Be patient** - Some checks may take a few seconds
5. **Check logs** - Terminal shows detailed logs for debugging

## 📞 Support

If you encounter issues:
1. Check the troubleshooting section above
2. Verify all configuration settings
3. Check the terminal for error messages
4. Make sure credentials are fresh

---

**Happy Checking! 🚀**
