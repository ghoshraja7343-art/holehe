#!/usr/bin/env python3
"""
Example usage of Instagram Bot
This script demonstrates various bot operations
"""

from instagram_bot import InstagramBot
import config
import time


def example_basic_login():
    """Example: Basic login and logout"""
    print("\n" + "=" * 60)
    print("Example 1: Basic Login and Logout")
    print("=" * 60)
    
    # Create bot instance
    bot = InstagramBot()
    
    # Get credentials from config
    username, password = config.get_credentials()
    
    # Login
    if bot.login(username, password):
        print("✅ Login successful!")
        
        # Do something...
        time.sleep(2)
        
        # Logout
        bot.logout()
    else:
        print("❌ Login failed!")


def example_follow_user():
    """Example: Follow a user"""
    print("\n" + "=" * 60)
    print("Example 2: Follow a User")
    print("=" * 60)
    
    bot = InstagramBot()
    username, password = config.get_credentials()
    
    if bot.login(username, password):
        # Follow a user
        bot.follow_user("instagram")
        
        # Wait a bit (to avoid rate limiting)
        time.sleep(5)
        
        bot.logout()


def example_like_photos():
    """Example: Like user's photos"""
    print("\n" + "=" * 60)
    print("Example 3: Like User's Photos")
    print("=" * 60)
    
    bot = InstagramBot()
    username, password = config.get_credentials()
    
    if bot.login(username, password):
        # Like 3 photos from a user
        bot.like_user_photos("instagram", amount=3)
        
        time.sleep(5)
        bot.logout()


def example_get_user_info():
    """Example: Get user information"""
    print("\n" + "=" * 60)
    print("Example 4: Get User Information")
    print("=" * 60)
    
    bot = InstagramBot()
    username, password = config.get_credentials()
    
    if bot.login(username, password):
        # Get user info
        info = bot.get_user_info("instagram")
        
        if info:
            print(f"\nUser Info:")
            print(f"Username: {info.get('username', 'N/A')}")
            print(f"Full Name: {info.get('full_name', 'N/A')}")
            print(f"Followers: {info.get('follower_count', 'N/A')}")
            print(f"Following: {info.get('following_count', 'N/A')}")
            print(f"Posts: {info.get('media_count', 'N/A')}")
            print(f"Biography: {info.get('biography', 'N/A')}")
        
        time.sleep(5)
        bot.logout()


def example_search_hashtag():
    """Example: Search for hashtag"""
    print("\n" + "=" * 60)
    print("Example 5: Search Hashtag")
    print("=" * 60)
    
    bot = InstagramBot()
    username, password = config.get_credentials()
    
    if bot.login(username, password):
        # Search for posts with hashtag
        posts = bot.search_hashtag("python")
        
        if posts:
            print(f"\nFound {len(posts)} posts with #python")
            print(f"First 5 post IDs: {posts[:5]}")
        
        time.sleep(5)
        bot.logout()


def example_upload_photo():
    """Example: Upload a photo"""
    print("\n" + "=" * 60)
    print("Example 6: Upload Photo")
    print("=" * 60)
    
    bot = InstagramBot()
    username, password = config.get_credentials()
    
    if bot.login(username, password):
        # Upload a photo (make sure the file exists!)
        photo_path = "path/to/your/photo.jpg"
        caption = "Hello Instagram! 🎉 #python #bot"
        
        # Uncomment the line below when you have a photo to upload
        # bot.upload_photo(photo_path, caption=caption)
        
        print("⚠️  Photo upload example skipped (no photo file specified)")
        
        time.sleep(5)
        bot.logout()


def example_get_followers():
    """Example: Get user's followers"""
    print("\n" + "=" * 60)
    print("Example 7: Get User's Followers")
    print("=" * 60)
    
    bot = InstagramBot()
    username, password = config.get_credentials()
    
    if bot.login(username, password):
        # Get followers of a user
        followers = bot.get_user_followers("instagram")
        
        if followers:
            print(f"\nFound {len(followers)} followers")
            print(f"First 5 follower IDs: {followers[:5]}")
        
        time.sleep(5)
        bot.logout()


def example_automated_engagement():
    """Example: Automated engagement with hashtag"""
    print("\n" + "=" * 60)
    print("Example 8: Automated Engagement")
    print("=" * 60)
    
    bot = InstagramBot()
    username, password = config.get_credentials()
    
    if bot.login(username, password):
        # Search for posts with a hashtag
        hashtag = "python"
        posts = bot.search_hashtag(hashtag)
        
        if posts:
            print(f"\nEngaging with posts from #{hashtag}")
            
            # Like first 5 posts
            for i, post_id in enumerate(posts[:5], 1):
                print(f"\nPost {i}/{5}")
                bot.like_photo(post_id)
                
                # Wait between actions to avoid rate limiting
                time.sleep(config.BOT_SETTINGS["delay_between_actions"])
        
        bot.logout()


def main():
    """Main function to run examples"""
    print("\n" + "=" * 60)
    print("Instagram Bot - Example Usage")
    print("=" * 60)
    print("\n⚠️  WARNING: This is for educational purposes only!")
    print("⚠️  Make sure to update config.py with your credentials first!\n")
    
    # Validate configuration
    if not config.validate_config():
        print("\n❌ Please update your credentials in config.py before running examples")
        return
    
    print("\nAvailable Examples:")
    print("1. Basic Login and Logout")
    print("2. Follow a User")
    print("3. Like User's Photos")
    print("4. Get User Information")
    print("5. Search Hashtag")
    print("6. Upload Photo")
    print("7. Get User's Followers")
    print("8. Automated Engagement")
    print("0. Exit")
    
    while True:
        try:
            choice = input("\nEnter example number to run (0 to exit): ").strip()
            
            if choice == "0":
                print("\n👋 Goodbye!")
                break
            elif choice == "1":
                example_basic_login()
            elif choice == "2":
                example_follow_user()
            elif choice == "3":
                example_like_photos()
            elif choice == "4":
                example_get_user_info()
            elif choice == "5":
                example_search_hashtag()
            elif choice == "6":
                example_upload_photo()
            elif choice == "7":
                example_get_followers()
            elif choice == "8":
                example_automated_engagement()
            else:
                print("❌ Invalid choice! Please enter a number between 0-8")
                
        except KeyboardInterrupt:
            print("\n\n👋 Interrupted by user. Goodbye!")
            break
        except Exception as e:
            print(f"\n❌ Error: {str(e)}")


if __name__ == "__main__":
    main()
