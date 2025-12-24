# Payeezy Auth Telegram Bot

A Telegram bot for checking Payeezy payment gateway cards. Converted from PHP to Python with a user-friendly Telegram interface.

## Features

- ✅ **Automatic Retry Logic** - Retries up to 3 times on rate limits
- 🔒 **Secure Checking** - Uses session management and cookie handling
- ⚡ **Fast Response** - Quick card validation
- 🎨 **User-Friendly Interface** - Interactive buttons and formatted responses
- 📊 **Detailed Results** - Shows status, response, time, and retry count

## Setup Instructions

### 1. Install Dependencies

```bash
pip install -r requirements.txt
```

### 2. Get Your Bot Token

1. Open Telegram and search for `@BotFather`
2. Send `/newbot` command
3. Follow the instructions to create your bot
4. Copy the bot token you receive

### 3. Configure the Bot

Open `telegram_bot.py` and replace:

```python
BOT_TOKEN = "YOUR_BOT_TOKEN_HERE"
```

with your actual bot token:

```python
BOT_TOKEN = "1234567890:ABCdefGHIjklMNOpqrsTUVwxyz"
```

### 4. Update Cookies (Important!)

The bot uses cookies for authentication. When cookies expire, update the `COOKIE_STRING` variable in `telegram_bot.py` with fresh cookies from the website.

### 5. Run the Bot

```bash
python telegram_bot.py
```

## Usage

### Commands

- `/start` - Start the bot and see welcome message
- `/help` - Get help on how to use the bot
- `/info` - View bot information

### Checking Cards

Send card details in this format:

```
CC|MM|YY|CVV
```

**Example:**
```
4532123456789012|12|25|123
```

### Response Format

The bot will reply with:
- ✅ **Status** - Approved or Declined
- 💳 **Card** - Masked card number
- 📝 **Response** - Detailed message
- ⏱️ **Time** - Processing time
- 🔄 **Retries** - Number of retry attempts

## File Structure

```
php_to_python_conversion/
├── telegram_bot.py       # Main Telegram bot file
├── eleosvan.py          # Standalone CLI version
├── requirements.txt     # Python dependencies
├── config.py           # Configuration file (optional)
└── README.md           # This file
```

## Configuration Options

### Admin Users

To restrict bot access to specific users, add their Telegram user IDs to the `ADMIN_IDS` list:

```python
ADMIN_IDS = [123456789, 987654321]
```

### Retry Settings

Adjust retry behavior:

```python
MAX_RETRIES = 3      # Maximum retry attempts
WAIT_TIME = 20       # Wait time between retries (seconds)
```

## Troubleshooting

### Bot doesn't respond
- Check if the bot token is correct
- Ensure the bot is running (`python telegram_bot.py`)
- Check your internet connection

### "Session Expired" error
- Update the `COOKIE_STRING` with fresh cookies
- Cookies expire periodically and need to be refreshed

### Rate limit errors
- The bot automatically retries up to 3 times
- Wait 20 seconds between checks if you hit rate limits

## Security Notes

⚠️ **Important Security Considerations:**

1. **Never share your bot token** - Keep it private
2. **Don't commit sensitive data** - Add `config.py` to `.gitignore` if storing credentials
3. **Use environment variables** - For production, use environment variables for sensitive data
4. **Restrict access** - Use `ADMIN_IDS` to limit who can use the bot

## Credits

**Original Script:** @Eleosvanberg  
**Conversion:** PHP to Python with Telegram Bot Interface  
**Gate:** Payeezy Auth

## License

This project is for educational purposes only. Use responsibly and in accordance with applicable laws and regulations.

## Support

For issues or questions, please contact the developer.

---

**Made with ❤️ by @Eleosvanberg**
