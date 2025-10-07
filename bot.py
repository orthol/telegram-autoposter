import os
import schedule
import time
import asyncio
import logging
from telegram import Bot
from telegram.error import TelegramError
from datetime import datetime

# Setup logging
logging.basicConfig(
    format='%(asasctime)s - %(name)s - %(levelname)s - %(message)s',
    level=logging.INFO
)
logger = logging.getLogger(__name__)

class TelegramAutoPoster:
    def __init__(self):
        # Get credentials from environment variables
        self.bot = Bot(token=os.environ['BOT_TOKEN'])
        self.destinations = [dest.strip() for dest in os.environ['DESTINATIONS'].split(',')]
        self.admin_username = os.environ.get('ADMIN_USERNAME', '@your_username')
        
        logger.info(f"🤖 Bot initialized for {len(self.destinations)} destinations")
        logger.info(f"👤 Admin: {self.admin_username}")
    
    async def post_message(self, image_url: str, title: str, description: str, price: str):
        """Post a message to all destinations"""
        caption = f"""🏷️ *{title}*

📝 {description}

💰 *Price: {price}*

🕒 Posted: {datetime.now().strftime('%Y-%m-%d %H:%M')}

📞 Contact: {self.admin_username}"""
        
        success_count = 0
        for destination in self.destinations:
            try:
                if image_url and image_url.startswith('http'):
                    # Post with image
                    await self.bot.send_photo(
                        chat_id=destination,
                        photo=image_url,
                        caption=caption,
                        parse_mode='Markdown'
                    )
                else:
                    # Text-only post
                    await self.bot.send_message(
                        chat_id=destination,
                        text=caption,
                        parse_mode='Markdown'
                    )
                
                success_count += 1
                logger.info(f"✅ Posted to {destination}")
                
                # Small delay to avoid rate limits
                await asyncio.sleep(2)
                
            except TelegramError as e:
                logger.error(f"❌ Failed to post to {destination}: {e}")
                continue
        
        logger.info(f"📤 Successfully posted to {success_count}/{len(self.destinations)} destinations")
        return success_count
    
    def setup_schedule(self):
        """Setup your posting schedule - CUSTOMIZE THESE TIMES AND CONTENT"""
        
        # ========================
        # 🕒 DAILY POSTS SCHEDULE
        # ========================
        
        # Morning Post - 9:00 AM
        schedule.every().day.at("09:00").do(
            lambda: asyncio.create_task(self.post_message(
                "https://images.unsplash.com/photo-1606811951341-6af47c7b2e0f?w=500",  # Example product image
                "🌅 Morning Special Offer",
                "Start your day with amazing deals! Limited stock available on our premium products.",
                "$49.99"
            ))
        )
        
        # Afternoon Post - 2:00 PM  
        schedule.every().day.at("14:00").do(
            lambda: asyncio.create_task(self.post_message(
                "https://images.unsplash.com/photo-1526170375885-4d8ecf77b99f?w=500",
                "🔥 Afternoon Hot Deal",
                "Don't miss this exclusive afternoon discount! Premium quality with warranty.",
                "$79.99"
            ))
        )
        
        # Evening Post - 6:00 PM
        schedule.every().day.at("18:00").do(
            lambda: asyncio.create_task(self.post_message(
                "",
                "📦 Evening Update",
                "Check out today's best deals and new arrivals in our store! Limited time offers available.",
                "Various Prices"
            ))
        )
        
        # ========================
        # 📅 WEEKLY SPECIAL POSTS
        # ========================
        
        # Saturday Special - 11:00 AM
        schedule.every().saturday.at("11:00").do(
            lambda: asyncio.create_task(self.post_message(
                "https://images.unsplash.com/photo-1505740420928-5e560c06d30e?w=500",
                "🎉 Weekend Special",
                "Special weekend discount on selected items! Perfect time to grab your favorites.",
                "$29.99"
            ))
        )
        
        # Sunday Clearance - 3:00 PM
        schedule.every().sunday.at("15:00").do(
            lambda: asyncio.create_task(self.post_message(
                "https://images.unsplash.com/photo-1560769629-975ec94e6a86?w=500",
                "🏷️ Sunday Clearance",
                "Last chance! Weekend clearance sale with massive discounts. Limited stock!",
                "$19.99"
            ))
        )
        
        # ========================
        # 🎯 ADD MORE POSTS BELOW
        # ========================
        # Example: Add Monday special
        # schedule.every().monday.at("10:00").do(
        #     lambda: asyncio.create_task(self.post_message(
        #         "https://example.com/image.jpg",
        #         "🚀 Monday Special",
        #         "Start your week with amazing deals!",
        #         "$39.99"
        #     ))
        # )
        
        logger.info("📅 Schedule setup completed with all posts")
    
    async def send_test_message(self):
        """Send a test message to verify bot is working"""
        try:
            test_caption = """✅ *Bot Test Successful!*

🤖 Your Telegram Auto-Poster is working perfectly!

📅 Posts will be sent automatically according to your schedule.

🕒 Next posts will be sent at:
• 09:00 - Morning Special
• 14:00 - Afternoon Deal  
• 18:00 - Evening Update

📞 Contact: {self.admin_username}"""
            
            for destination in self.destinations:
                await self.bot.send_message(
                    chat_id=destination,
                    text=test_caption,
                    parse_mode='Markdown'
                )
                await asyncio.sleep(2)
            
            logger.info("✅ Test message sent to all destinations")
        except Exception as e:
            logger.error(f"❌ Test failed: {e}")

def run_bot():
    """Main function to run the bot"""
    poster = TelegramAutoPoster()
    poster.setup_schedule()
    
    # Send startup test message
    asyncio.run(poster.send_test_message())
    
    logger.info("🤖 Telegram Auto Poster Started Successfully!")
    logger.info("📋 Scheduled posts are active")
    logger.info("🔄 Bot is running 24/7 on Railway")
    logger.info("⏰ Next posts will be sent automatically")
    
    # Keep the bot running and check schedule
    while True:
        schedule.run_pending()
        time.sleep(60)  # Check every minute

if __name__ == '__main__':
    run_bot()