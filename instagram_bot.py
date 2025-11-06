#!/usr/bin/env python3
"""
Instagram Bot using InstaBot Library
Educational purposes only - Use responsibly and comply with Instagram's Terms of Service
"""

from instabot import Bot
import os
import sys
import time
from datetime import datetime


class InstagramBot:
    """Instagram Bot wrapper class for easy automation"""
    
    def __init__(self, username=None, password=None):
        """
        Initialize the Instagram Bot
        
        Args:
            username (str): Instagram username
            password (str): Instagram password
        """
        self.bot = Bot()
        self.username = username
        self.password = password
        self.logged_in = False
        
    def login(self, username=None, password=None):
        """
        Login to Instagram
        
        Args:
            username (str): Instagram username (optional if set in __init__)
            password (str): Instagram password (optional if set in __init__)
            
        Returns:
            bool: True if login successful, False otherwise
        """
        try:
            # Use provided credentials or fall back to instance variables
            user = username or self.username
            pwd = password or self.password
            
            if not user or not pwd:
                print("❌ Error: Username and password are required!")
                return False
            
            print(f"🔐 Attempting to login as {user}...")
            self.bot.login(username=user, password=pwd)
            self.logged_in = True
            self.username = user
            print(f"✅ Successfully logged in as {user}")
            return True
            
        except Exception as e:
            print(f"❌ Login failed: {str(e)}")
            self.logged_in = False
            return False
    
    def logout(self):
        """Logout from Instagram"""
        if self.logged_in:
            print("👋 Logging out...")
            self.bot.logout()
            self.logged_in = False
            print("✅ Logged out successfully")
    
    def upload_photo(self, photo_path, caption=""):
        """
        Upload a photo to Instagram
        
        Args:
            photo_path (str): Path to the photo file
            caption (str): Caption for the photo
            
        Returns:
            bool: True if upload successful, False otherwise
        """
        if not self.logged_in:
            print("❌ Error: Not logged in!")
            return False
        
        if not os.path.exists(photo_path):
            print(f"❌ Error: Photo file not found: {photo_path}")
            return False
        
        try:
            print(f"📸 Uploading photo: {photo_path}")
            result = self.bot.upload_photo(photo_path, caption=caption)
            if result:
                print("✅ Photo uploaded successfully!")
            else:
                print("❌ Photo upload failed")
            return result
        except Exception as e:
            print(f"❌ Upload error: {str(e)}")
            return False
    
    def follow_user(self, username):
        """
        Follow a user
        
        Args:
            username (str): Username to follow
            
        Returns:
            bool: True if successful, False otherwise
        """
        if not self.logged_in:
            print("❌ Error: Not logged in!")
            return False
        
        try:
            print(f"👤 Following user: {username}")
            result = self.bot.follow(username)
            if result:
                print(f"✅ Successfully followed {username}")
            else:
                print(f"❌ Failed to follow {username}")
            return result
        except Exception as e:
            print(f"❌ Follow error: {str(e)}")
            return False
    
    def unfollow_user(self, username):
        """
        Unfollow a user
        
        Args:
            username (str): Username to unfollow
            
        Returns:
            bool: True if successful, False otherwise
        """
        if not self.logged_in:
            print("❌ Error: Not logged in!")
            return False
        
        try:
            print(f"👤 Unfollowing user: {username}")
            result = self.bot.unfollow(username)
            if result:
                print(f"✅ Successfully unfollowed {username}")
            else:
                print(f"❌ Failed to unfollow {username}")
            return result
        except Exception as e:
            print(f"❌ Unfollow error: {str(e)}")
            return False
    
    def like_photo(self, media_id):
        """
        Like a photo
        
        Args:
            media_id (str): Media ID to like
            
        Returns:
            bool: True if successful, False otherwise
        """
        if not self.logged_in:
            print("❌ Error: Not logged in!")
            return False
        
        try:
            print(f"❤️ Liking photo: {media_id}")
            result = self.bot.like(media_id)
            if result:
                print("✅ Photo liked successfully!")
            else:
                print("❌ Failed to like photo")
            return result
        except Exception as e:
            print(f"❌ Like error: {str(e)}")
            return False
    
    def comment_photo(self, media_id, comment_text):
        """
        Comment on a photo
        
        Args:
            media_id (str): Media ID to comment on
            comment_text (str): Comment text
            
        Returns:
            bool: True if successful, False otherwise
        """
        if not self.logged_in:
            print("❌ Error: Not logged in!")
            return False
        
        try:
            print(f"💬 Commenting on photo: {media_id}")
            result = self.bot.comment(media_id, comment_text)
            if result:
                print("✅ Comment posted successfully!")
            else:
                print("❌ Failed to post comment")
            return result
        except Exception as e:
            print(f"❌ Comment error: {str(e)}")
            return False
    
    def get_user_info(self, username):
        """
        Get user information
        
        Args:
            username (str): Username to get info for
            
        Returns:
            dict: User information or None if failed
        """
        if not self.logged_in:
            print("❌ Error: Not logged in!")
            return None
        
        try:
            print(f"ℹ️ Getting info for user: {username}")
            user_id = self.bot.get_user_id_from_username(username)
            if user_id:
                info = self.bot.get_user_info(user_id)
                print(f"✅ Retrieved info for {username}")
                return info
            else:
                print(f"❌ User not found: {username}")
                return None
        except Exception as e:
            print(f"❌ Error getting user info: {str(e)}")
            return None
    
    def get_user_followers(self, username):
        """
        Get list of user's followers
        
        Args:
            username (str): Username to get followers for
            
        Returns:
            list: List of follower user IDs or None if failed
        """
        if not self.logged_in:
            print("❌ Error: Not logged in!")
            return None
        
        try:
            print(f"👥 Getting followers for: {username}")
            user_id = self.bot.get_user_id_from_username(username)
            if user_id:
                followers = self.bot.get_user_followers(user_id)
                print(f"✅ Found {len(followers)} followers")
                return followers
            else:
                print(f"❌ User not found: {username}")
                return None
        except Exception as e:
            print(f"❌ Error getting followers: {str(e)}")
            return None
    
    def get_user_following(self, username):
        """
        Get list of users that a user is following
        
        Args:
            username (str): Username to get following list for
            
        Returns:
            list: List of following user IDs or None if failed
        """
        if not self.logged_in:
            print("❌ Error: Not logged in!")
            return None
        
        try:
            print(f"👥 Getting following list for: {username}")
            user_id = self.bot.get_user_id_from_username(username)
            if user_id:
                following = self.bot.get_user_following(user_id)
                print(f"✅ Found {len(following)} following")
                return following
            else:
                print(f"❌ User not found: {username}")
                return None
        except Exception as e:
            print(f"❌ Error getting following: {str(e)}")
            return None
    
    def like_user_photos(self, username, amount=5):
        """
        Like a user's recent photos
        
        Args:
            username (str): Username whose photos to like
            amount (int): Number of photos to like (default: 5)
            
        Returns:
            bool: True if successful, False otherwise
        """
        if not self.logged_in:
            print("❌ Error: Not logged in!")
            return False
        
        try:
            print(f"❤️ Liking {amount} photos from {username}")
            result = self.bot.like_user(username, amount=amount)
            if result:
                print(f"✅ Successfully liked photos from {username}")
            else:
                print(f"❌ Failed to like photos from {username}")
            return result
        except Exception as e:
            print(f"❌ Error liking photos: {str(e)}")
            return False
    
    def search_hashtag(self, hashtag):
        """
        Search for posts with a specific hashtag
        
        Args:
            hashtag (str): Hashtag to search for (without #)
            
        Returns:
            list: List of media IDs or None if failed
        """
        if not self.logged_in:
            print("❌ Error: Not logged in!")
            return None
        
        try:
            print(f"🔍 Searching for hashtag: #{hashtag}")
            medias = self.bot.get_hashtag_medias(hashtag)
            print(f"✅ Found {len(medias)} posts with #{hashtag}")
            return medias
        except Exception as e:
            print(f"❌ Error searching hashtag: {str(e)}")
            return None


def main():
    """Main function with example usage"""
    print("=" * 60)
    print("Instagram Bot - InstaBot Library")
    print("=" * 60)
    print("\n⚠️  WARNING: This is for educational purposes only!")
    print("⚠️  Using automation may violate Instagram's Terms of Service")
    print("⚠️  and could result in account restrictions or bans.\n")
    
    # Example usage
    print("📝 Example Usage:\n")
    print("from instagram_bot import InstagramBot")
    print("")
    print("# Create bot instance")
    print("bot = InstagramBot()")
    print("")
    print("# Login")
    print("bot.login('your_username', 'your_password')")
    print("")
    print("# Follow a user")
    print("bot.follow_user('instagram')")
    print("")
    print("# Like user's photos")
    print("bot.like_user_photos('instagram', amount=3)")
    print("")
    print("# Upload a photo")
    print("bot.upload_photo('path/to/photo.jpg', caption='Hello Instagram!')")
    print("")
    print("# Get user info")
    print("info = bot.get_user_info('instagram')")
    print("")
    print("# Search hashtag")
    print("posts = bot.search_hashtag('python')")
    print("")
    print("# Logout")
    print("bot.logout()")
    print("\n" + "=" * 60)
    
    # Interactive mode
    print("\n💡 To use this bot, import it in your Python script")
    print("💡 See README_INSTAGRAM_BOT.md for detailed instructions\n")


if __name__ == "__main__":
    main()
