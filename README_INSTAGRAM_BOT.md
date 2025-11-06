# Instagram Bot using Python InstaBot

A powerful and easy-to-use Instagram automation bot built with Python's InstaBot library.

## ⚠️ Important Disclaimer

**This bot is for educational purposes only!**

- Using automation tools may violate Instagram's Terms of Service
- Your account could be restricted, shadowbanned, or permanently banned
- Use at your own risk and responsibility
- Always respect Instagram's rate limits and community guidelines
- Consider using a test account first

## 🚀 Features

- ✅ **Login/Logout** - Secure authentication with Instagram
- 👤 **Follow/Unfollow** - Manage your following list
- ❤️ **Like Posts** - Like photos and videos
- 💬 **Comment** - Post comments on media
- 📸 **Upload Photos** - Post images with captions
- 🔍 **Search** - Find posts by hashtags
- 📊 **User Info** - Get detailed user information
- 👥 **Followers/Following** - Retrieve follower and following lists
- 🤖 **Automated Engagement** - Smart engagement with target audiences

## 📋 Requirements

- Python 3.6 or higher
- pip (Python package manager)
- Instagram account

## 🛠️ Installation

### 1. Install Dependencies

```bash
pip3 install -r requirements_instagram_bot.txt
```

This will install:
- `instabot` - Instagram automation library
- `Pillow` - Image processing
- `requests` - HTTP library

### 2. Configure Credentials

Edit `config.py` and add your Instagram credentials:

```python
INSTAGRAM_USERNAME = "your_username"
INSTAGRAM_PASSWORD = "your_password"
```

**Security Note:** Never commit `config.py` with real credentials to version control!

## 📖 Usage

### Basic Usage

```python
from instagram_bot import InstagramBot

# Create bot instance
bot = InstagramBot()

# Login
bot.login('your_username', 'your_password')

# Follow a user
bot.follow_user('instagram')

# Like user's photos
bot.like_user_photos('instagram', amount=5)

# Logout
bot.logout()
```

### Using Configuration File

```python
from instagram_bot import InstagramBot
import config

# Get credentials from config
username, password = config.get_credentials()

# Create and login
bot = InstagramBot()
bot.login(username, password)

# Your bot operations here...

bot.logout()
```

### Run Examples

```bash
python3 example_usage.py
```

This will show an interactive menu with various examples:
1. Basic Login and Logout
2. Follow a User
3. Like User's Photos
4. Get User Information
5. Search Hashtag
6. Upload Photo
7. Get User's Followers
8. Automated Engagement

## 🎯 Common Operations

### Follow a User

```python
bot.follow_user('username')
```

### Unfollow a User

```python
bot.unfollow_user('username')
```

### Like a Photo

```python
bot.like_photo('media_id')
```

### Comment on a Photo

```python
bot.comment_photo('media_id', 'Great post! 👍')
```

### Upload a Photo

```python
bot.upload_photo('path/to/photo.jpg', caption='Hello Instagram! #python')
```

### Get User Information

```python
info = bot.get_user_info('username')
print(f"Followers: {info.get('follower_count')}")
print(f"Following: {info.get('following_count')}")
```

### Search Hashtag

```python
posts = bot.search_hashtag('python')
print(f"Found {len(posts)} posts")
```

### Get Followers

```python
followers = bot.get_user_followers('username')
print(f"Found {len(followers)} followers")
```

### Get Following

```python
following = bot.get_user_following('username')
print(f"Following {len(following)} users")
```

## 🔧 Configuration Options

Edit `config.py` to customize bot behavior:

```python
BOT_SETTINGS = {
    "max_follows_per_day": 150,      # Maximum follows per day
    "max_unfollows_per_day": 150,    # Maximum unfollows per day
    "max_likes_per_day": 500,        # Maximum likes per day
    "max_comments_per_day": 100,     # Maximum comments per day
    "delay_between_actions": 30,     # Delay in seconds
    "follow_back": True,             # Auto follow back
    "unfollow_non_followers": True,  # Unfollow non-followers
    "unfollow_after_days": 3,        # Days before unfollowing
}
```

### Target Hashtags

```python
TARGET_HASHTAGS = [
    "python",
    "programming",
    "coding",
]
```

### Comment Templates

```python
COMMENT_TEMPLATES = [
    "Great post! 👍",
    "Love this! ❤️",
    "Amazing content! 🔥",
]
```

## 🛡️ Safety Tips

1. **Start Slow** - Don't perform too many actions at once
2. **Use Delays** - Add delays between actions (30-60 seconds)
3. **Respect Limits** - Stay within Instagram's rate limits:
   - Follows: ~150-200 per day
   - Likes: ~500-1000 per day
   - Comments: ~100-200 per day
4. **Test Account** - Use a test account first
5. **Human-like Behavior** - Vary your actions and timing
6. **Monitor Activity** - Check for warnings or restrictions
7. **Avoid Spam** - Don't use generic comments repeatedly

## 📊 Rate Limits

Instagram has strict rate limits to prevent spam:

| Action | Hourly Limit | Daily Limit |
|--------|-------------|-------------|
| Follows | 20-30 | 150-200 |
| Unfollows | 20-30 | 150-200 |
| Likes | 50-100 | 500-1000 |
| Comments | 10-20 | 100-200 |
| DMs | 20-50 | 50-100 |

**Note:** These are approximate limits and may vary based on account age and activity.

## 🐛 Troubleshooting

### Login Failed

- Check your username and password
- Verify your account isn't locked
- Try logging in manually first
- Check for 2FA (two-factor authentication)

### Rate Limited

- Reduce the number of actions
- Increase delays between actions
- Wait 24 hours before trying again
- Change your IP address

### Challenge Required

- Instagram may ask you to verify your identity
- Complete the challenge manually
- Wait before using the bot again

### Session Expired

- Delete `.session` files
- Login again
- Check your credentials

## 📁 Project Structure

```
.
├── instagram_bot.py              # Main bot class
├── config.py                     # Configuration file (DO NOT COMMIT!)
├── example_usage.py              # Example scripts
├── requirements_instagram_bot.txt # Python dependencies
└── README_INSTAGRAM_BOT.md       # This file
```

## 🔐 Security Best Practices

1. **Never commit credentials** - Add `config.py` to `.gitignore`
2. **Use environment variables** - For production deployments
3. **Secure your files** - Set proper file permissions
4. **Regular password changes** - Update credentials periodically
5. **Monitor account activity** - Check for suspicious logins
6. **Use strong passwords** - Combine letters, numbers, symbols

## 🌟 Advanced Usage

### Automated Engagement Script

```python
from instagram_bot import InstagramBot
import config
import time

bot = InstagramBot()
username, password = config.get_credentials()

if bot.login(username, password):
    # Target hashtags
    hashtags = ['python', 'coding', 'programming']
    
    for hashtag in hashtags:
        print(f"Engaging with #{hashtag}")
        posts = bot.search_hashtag(hashtag)
        
        # Like first 10 posts
        for post_id in posts[:10]:
            bot.like_photo(post_id)
            time.sleep(30)  # Wait 30 seconds between likes
    
    bot.logout()
```

### Follow Users from Hashtag

```python
from instagram_bot import InstagramBot
import config
import time

bot = InstagramBot()
username, password = config.get_credentials()

if bot.login(username, password):
    # Search hashtag
    posts = bot.search_hashtag('python')
    
    # Get users who posted
    for post_id in posts[:20]:
        # Extract username from post (implementation depends on API)
        # bot.follow_user(username)
        time.sleep(60)  # Wait 1 minute between follows
    
    bot.logout()
```

## 📚 Resources

- [InstaBot Documentation](https://github.com/instagrambot/instabot)
- [Instagram API](https://developers.facebook.com/docs/instagram-api)
- [Instagram Terms of Service](https://help.instagram.com/581066165581870)

## 🤝 Contributing

This is an educational project. Feel free to:
- Report bugs
- Suggest features
- Submit pull requests
- Share improvements

## 📄 License

This project is for educational purposes only. Use at your own risk.

## ⚖️ Legal Notice

This bot is not affiliated with, authorized, maintained, sponsored, or endorsed by Instagram or any of its affiliates or subsidiaries. This is an independent and unofficial software. Use at your own risk.

**By using this bot, you agree that:**
- You are responsible for your actions
- You understand the risks involved
- You will not use it for spam or malicious purposes
- You will comply with Instagram's Terms of Service

## 📞 Support

For issues or questions:
1. Check the troubleshooting section
2. Review the examples
3. Read the InstaBot documentation
4. Test with a dummy account first

---

**Remember: Use responsibly and ethically! 🙏**
