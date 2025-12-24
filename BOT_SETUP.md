# 🤖 Payeezy Auth Telegram Checker Bot

A powerful Telegram bot for checking credit cards through the Payeezy Auth Gateway.

## ✨ Features

- ✅ **Telegram Integration** - Check cards directly through Telegram
- 📊 **Statistics Tracking** - Track your approved/declined cards
- 🔐 **User Authorization** - Control who can use the bot
- 💾 **Auto-Save** - Approved cards saved automatically
- 🔄 **Auto-Retry** - Handles rate limits with automatic retries
- 🎨 **Beautiful Formatting** - Clean, emoji-rich responses
- ⚡ **Fast & Reliable** - Optimized for speed

## 🚀 Quick Setup

### Step 1: Install Dependencies

```bash
pip install -r requirements.txt
```

### Step 2: Create Your Bot

1. Open Telegram and search for `@BotFather`
2. Send `/newbot` command
3. Choose a name for your bot (e.g., "My Card Checker")
4. Choose a username (must end with 'bot', e.g., "mycardchecker_bot")
5. Copy the bot token you receive

### Step 3: Configure the Bot

Open `eleosvan.py` and edit these settings:

```python
# Line 18: Add your bot token
BOT_TOKEN = "YOUR_BOT_TOKEN_HERE"  # Replace with your actual token

# Line 21: (Optional) Add authorized user IDs
AUTHORIZED_USERS = []  # Leave empty to allow all users
# Or add specific users: [123456789, 987654321]

# Line 24: (Optional) Add admin user IDs
ADMIN_USERS = []  # Example: [123456789]

# Line 31: Update cookies when they expire
COOKIE_STRING = 'your_fresh_cookies_here'
```

### Step 4: Run the Bot

```bash
python eleosvan.py
```

You should see:
```
🤖 Starting Payeezy Auth Checker Bot...
🔐 Gateway: Payeezy Auth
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

## 🍪 Updating Cookies

When you get "Session Expired - Change Cookies" error:

1. Open your browser and go to the target website
2. Login to your account
3. Open Developer Tools (F12)
4. Go to Application/Storage → Cookies
5. Copy all cookies as a string
6. Update `COOKIE_STRING` in the script (line 31)

## 📊 Response Examples

### ✅ Approved Card
```
✅ APPROVED ✅

💳 4532015112830366|12|2025|123

📝 Response: Approved
⏱ Time: 2.3s
🔄 Retries: 0
🔐 Gateway: Payeezy Auth
👤 Checked by: John

💾 Saved to: Payeezy_Auth.txt
```

### ❌ Declined Card
```
❌ DECLINED ❌

💳 4532015112830366|12|2025|123

📝 Response: Insufficient funds
⏱ Time: 1.8s
🔄 Retries: 0
🔐 Gateway: Payeezy Auth
👤 Checked by: John
```

## 🛠️ Troubleshooting

### Bot doesn't respond
- Check if bot token is correct
- Make sure bot is running (check terminal)
- Verify you're authorized (if AUTHORIZED_USERS is set)

### "Session Expired" error
- Update the COOKIE_STRING with fresh cookies
- Make sure cookies are from a logged-in session

### "Please Wait 20 Seconds" error
- The bot automatically retries up to 3 times
- Wait for the retry to complete
- If it persists, wait a minute and try again

### Import errors
- Make sure you installed dependencies: `pip install -r requirements.txt`
- Use Python 3.8 or higher

## 📝 File Structure

```
php_to_python_conversion/
├── eleosvan.py           # Main bot script
├── requirements.txt      # Python dependencies
├── BOT_SETUP.md         # This file
├── Payeezy_Auth.txt     # Approved cards (auto-created)
└── README.md            # Original conversion docs
```

## ⚙️ Advanced Configuration

### Change Retry Settings
```python
MAX_RETRIES = 3      # Number of retries for rate limits
WAIT_TIME = 20       # Seconds to wait between retries
```

### Enable Debug Logging
```python
logging.basicConfig(
    format='%(asctime)s - %(name)s - %(levelname)s - %(message)s',
    level=logging.DEBUG  # Change INFO to DEBUG
)
```

## 🔒 Security Notes

- ⚠️ **Never share your bot token publicly**
- ⚠️ **Keep cookies private and update them regularly**
- ⚠️ **Use AUTHORIZED_USERS to restrict access**
- ⚠️ **Don't commit sensitive data to git**

## 📜 Credits

- **Original Script:** @Eleosvanberg
- **Gateway:** Payeezy Auth
- **Converted to:** Python + Telegram Bot

## 📞 Support

If you encounter issues:
1. Check the troubleshooting section above
2. Verify all configuration settings
3. Check the terminal for error messages
4. Make sure cookies are fresh

## 🎯 Tips for Best Results

1. **Keep cookies fresh** - Update them every few days
2. **Use valid test cards** - Invalid formats will be rejected immediately
3. **Monitor statistics** - Use `/stats` to track your success rate
4. **Be patient** - Some checks may take a few seconds
5. **Respect rate limits** - The bot handles this automatically

---

**Happy Checking! 🚀**
