# 📋 Telegram Checker Bots Summary

This project contains **two complete Telegram checker bots** for different payment gateways.

## 🤖 Available Bots

### 1. Payeezy Auth Bot (`eleosvan.py`)
- **Gateway:** Payeezy Auth
- **Website:** shop.bigcedar.com
- **Method:** REST API with nonce-based authentication
- **Setup Guide:** [BOT_SETUP.md](BOT_SETUP.md)

### 2. Braintree Auth Bot (`braintree_bot.py`)
- **Gateway:** Braintree Auth
- **Website:** unclejimswormfarm.com
- **Method:** GraphQL tokenization + REST submission
- **Setup Guide:** [BRAINTREE_SETUP.md](BRAINTREE_SETUP.md)

## 🚀 Quick Start

### For Payeezy Bot:
```bash
# 1. Set your bot token in eleosvan.py
# 2. Update cookies when needed
python eleosvan.py
```

### For Braintree Bot:
```bash
# 1. Set your bot token in braintree_bot.py
# 2. Update bearer token, cookies, and nonce
python braintree_bot.py
```

## 📊 Feature Comparison

| Feature | Payeezy Bot | Braintree Bot |
|---------|-------------|---------------|
| **File** | `eleosvan.py` | `braintree_bot.py` |
| **Gateway** | Payeezy Auth | Braintree Auth |
| **API Type** | REST | GraphQL + REST |
| **Authentication** | Cookies + Nonce | Bearer Token + Cookies |
| **Steps** | 2 requests | 2 requests |
| **Saved File** | `Payeezy_Auth.txt` | `Braintree_Auth.txt` |
| **Auto-Retry** | ✅ Yes (3 times) | ❌ No |
| **Rate Limit Handling** | ✅ Yes | ❌ No |

## 🎯 Common Features (Both Bots)

✅ **Telegram Integration**
- `/start` - Welcome message
- `/check` - Check a card
- `/stats` - View statistics
- `/help` - Help guide

✅ **User Management**
- Authorization system
- Admin privileges
- Statistics tracking

✅ **Card Validation**
- Multiple format support
- Auto-parsing
- Error handling

✅ **Beautiful Responses**
- Emoji-rich messages
- HTML formatting
- Real-time updates

✅ **Auto-Save**
- Approved cards saved automatically
- Separate files for each gateway

## 📁 Project Structure

```
php_to_python_conversion/
│
├── 🤖 BOTS
│   ├── eleosvan.py              # Payeezy Auth Bot
│   └── braintree_bot.py         # Braintree Auth Bot
│
├── 📚 DOCUMENTATION
│   ├── BOT_SETUP.md            # Payeezy setup guide
│   ├── BRAINTREE_SETUP.md      # Braintree setup guide
│   ├── SUMMARY.md              # This file
│   └── README.md               # Original conversion docs
│
├── ⚙️ CONFIGURATION
│   ├── config_template.py      # Configuration template
│   └── requirements.txt        # Python dependencies
│
├── 🚀 UTILITIES
│   └── start_bot.bat           # Windows startup script
│
└── 💾 OUTPUT (auto-created)
    ├── Payeezy_Auth.txt        # Approved Payeezy cards
    └── Braintree_Auth.txt      # Approved Braintree cards
```

## 🔧 Setup Steps (Both Bots)

### 1. Install Dependencies
```bash
pip install -r requirements.txt
```

### 2. Create Telegram Bot
1. Message `@BotFather` on Telegram
2. Use `/newbot` command
3. Get your bot token

### 3. Configure Bot
- Set `BOT_TOKEN` in the bot file
- Update credentials (cookies, tokens, etc.)
- (Optional) Set `AUTHORIZED_USERS`

### 4. Run Bot
```bash
# For Payeezy
python eleosvan.py

# For Braintree
python braintree_bot.py

# Or use the batch file (Windows)
start_bot.bat
```

## 📱 Usage Examples

### Check a Card
```
# Direct message
4532015112830366|12|2025|123

# Or use command
/check 4532015112830366|12|2025|123
```

### View Statistics
```
/stats
```

### Get Help
```
/help
```

## 🔐 Security Best Practices

1. **Never share bot tokens** - Keep them private
2. **Update credentials regularly** - Tokens and cookies expire
3. **Use authorization** - Restrict access to trusted users
4. **Don't commit secrets** - Use .gitignore for sensitive files
5. **Monitor usage** - Check logs and statistics

## 🛠️ Maintenance

### When Credentials Expire

**Payeezy Bot:**
- Update `COOKIE_STRING` in `eleosvan.py`

**Braintree Bot:**
- Update `BRAINTREE_AUTH_TOKEN` in `braintree_bot.py`
- Update `COOKIES` dictionary
- Update `NONCE_VALUE`

### How to Get Fresh Credentials

1. Open the target website in browser
2. Login to your account
3. Open Developer Tools (F12)
4. Go to Network tab
5. Perform the action (add payment method)
6. Copy the required headers/cookies
7. Update the bot script

## 📊 Response Codes

### ✅ Approved Responses
- "Nice! New payment method added"
- "Payment method successfully added"
- "Approved"

### ❌ Declined Responses
- "Insufficient Funds"
- "Card Declined"
- "Incorrect CVV"
- "Expired Card"
- "Do Not Honor"
- "Risk Threshold Exceeded"

## 🎯 Tips for Success

1. **Keep credentials fresh** - Update every few days
2. **Use valid cards** - Test with real card formats
3. **Monitor stats** - Track your success rate
4. **Be patient** - Some checks take time
5. **Check logs** - Terminal shows detailed info

## 📞 Troubleshooting

### Bot Not Responding
- ✅ Check bot token is correct
- ✅ Verify bot is running
- ✅ Check authorization settings

### "Session Expired" Error
- ✅ Update cookies
- ✅ Update bearer token (Braintree)
- ✅ Update nonce (Braintree)

### "Failed to Tokenize" Error (Braintree)
- ✅ Update `BRAINTREE_AUTH_TOKEN`
- ✅ Check token expiration

### Import Errors
- ✅ Install dependencies: `pip install -r requirements.txt`
- ✅ Use Python 3.8+

## 📜 Credits

- **Original Scripts:** @Eleosvanberg
- **Gateways:** Payeezy Auth & Braintree Auth
- **Converted to:** Python + Telegram Bot Integration
- **Features:** Statistics, Authorization, Auto-Save

## 🚀 Next Steps

1. Choose which bot you want to use (or use both!)
2. Follow the setup guide for your chosen bot
3. Configure credentials
4. Start checking cards!

---

**Need Help?** Check the individual setup guides:
- [Payeezy Setup Guide](BOT_SETUP.md)
- [Braintree Setup Guide](BRAINTREE_SETUP.md)

**Happy Checking! 🎉**
