import asyncio
import json
import os
import random
import string
from datetime import datetime, timedelta
from pathlib import Path
from telegram import Update, InlineKeyboardButton, InlineKeyboardMarkup
from telegram.ext import Application, CommandHandler, CallbackQueryHandler, ContextTypes, filters
from telegram.constants import ParseMode
import aiosqlite

# ===== CONFIGURATION =====
BOT_TOKEN = os.getenv("BOT_TOKEN", "7668299541:AAFPHSoNTh2dtvcet8y9-csapvIm_ersPs4")
ADMIN_IDS = json.loads(os.getenv("ADMIN_IDS", "[8572625619]"))
DOMAINS_FOLDER = "domains"  # Folder kung nasan lahat ng txt files

# ===== DOMAIN MAPPING =====
DOMAIN_MAPPING = {
    "accountmt.mobilelegends.com": "account_ML.txt",
    "mobilelegends.com": "ml.txt",
    "garena.com": "garena.txt",
    "garena.gaslite": "gaslite.txt",
    "sso.garena.com": "sso_garena.txt",
    "authgop.garena.com/universal/oauth": "ghost_link.txt",
    "authgop": "authgop.txt",
    "roblox.com": "roblox.txt",
    "authgop.garena.com/oauth/login": "elite_access.txt",
    "auth.garena.com/ui/login": "paldo_entry.txt",
    "auth.garena.com/oauth/login": "auth_point.txt",
    "sso.garena.com/universal/login": "uni_link.txt",
    "sso.garena.com/ui/register": "reg_link.txt",
    "100082.connect.garena.com": "100082.txt",
    "mtacc.mobilelegends.com": "MTACC.txt",
    "play.mobilelegends.com": "PLAY.ML.txt",
    "m.mobilelegends.com": "ML.M.txt",
    "Codashop": "codashop.txt",
    "Valorant": "valorant.txt",
    "Vivamax": "VIV.txt",
    "Paypal": "paypal.txt",
    "Spotify": "spotify.txt",
    "PUBG": "pubg.txt",
    "riotgames": "riotgames.txt",
    "Gmail": "gmail.txt",
    "Netflix": "netflix.txt",
    "miniclip": "8BALL.txt",
    "clashofclan": "clashofclan.txt",
    "Hotmail": "hotmail.txt",
    "Facebook": "facebook.txt",
    "Amazon": "Amazon.txt",
    "Cyberpunk": "cyberpunk.txt",
    "bili-bili": "bilibili.txt",
    "Halo": "halo.txt",
    "tiktok": "tiktok.txt",
    "LOL2": "LOL.txt",
    "Honkai": "honkai.txt",
    "FIFA": "fifa.txt",
    "Fortnite": "fortnite.txt",
    "Genshin": "genshin.txt",
    "Apex": "apex.txt",
    "Dota2": "dota2.txt",
    "Warzone": "warzone.txt",
    "Minecraft": "minecraft.txt",
    "Steam": "steam.txt",
    "EpicGames": "epicgames.txt",
    "playstatiom": "psn.txt",
    "Xbox": "xbox.txt",
    "Twitch": "twitch.txt",
    "Discord": "discord.txt",
    "Snapchat": "snapchat.txt",
    "Twitter": "twitter.txt",
    "Instagram": "instagram.txt",
    "LinkedIn": "linked.txt",
    "uber": "ubereats.txt",
    "SpotifyPremium": "spotifyPrem.txt",
    "HBOMax": "hbomax.txt",
    "Crunchyroll": "crunchyroll.txt",
    "Disney+": "disney.txt",
    "YouTube": "youtube.txt",
    "GoogleDrive": "googledrive.txt",
    "Dropbox": "dropbox.txt",
    "OneDrive": "onedrive.txt",
    "SoundCloud": "soundcloud.txt",
    "Deezer": "deezer.txt",
    "Telegram": "telegram.txt",
    "Signal": "signal.txt",
    "Yahoo": "yahoo.txt",
    "Reddit": "reddit.txt",
    "VK": "vk.txt",
    "WeChat": "wechat.txt",
    "WhatsApp": "whatsapp.txt",
    "Skype": "skype.txt",
    "Zoom": "zoom.txt",
    "Slack": "slack.txt",
    "Pinterest": "pinterest.txt",
    "Ebay": "ebay.txt",
    "Shopee": "shopee.txt",
    "Lazada": "lazada.txt",
    "AliExpress": "aliexpress.txt",
    "Github": "github.txt",
    "Temu": "temu.txt",
    "brawlstar": "brawlstar.txt",
    "Freefire": "freefire.txt",
    "crossfire": "cf.txt",
    "hulu": "hulu.txt",
    "100050.connect.garena.com": "100050.txt",
    "100054.connect.garena.com": "100054.txt",
    "100055.connect.garena.com": "100055.txt",
    "100058.connect.garena.com": "100058.txt",
    "100070.connect.garena.com": "100070.txt",
    "100071.connect.garena.com": "100071.txt",
    "100072.connect.garena.com": "100072.txt",
    "100080.connect.garena.com": "100080.txt",
    "100099.connect.garena.com": "100099.txt",
    "100101.connect.garena.com": "100101.txt",
    "100124.connect.garena.com": "100124.txt",
    "199955.connect.garena.com": "199955.txt",
    "199971.connect.garena.com": "199971.txt",
    "200074.connect.garena.com": "200074.txt",
    "200093.connect.garena.com": "200093.txt",
    "211181.connect.garena.com": "211181.txt",
    "211188.connect.garena.com": "211188.txt",
    "211193.connect.garena.com": "211193.txt",
    "211212.connect.garena.com": "211212.txt",
    "311155.connect.garena.com": "311155.txt",
    "666686.connect.garena.com": "666686.txt",
    "999943.connect.garena.com": "999943.txt",
    "dailytask.lol.garena.com": "dailytask.txt",
    "www.topupgarena.com": "topup.txt",
    "refer.lol.garena.com": "refer.txt",
    "daily.hon.garena.com": "dailyhon.txt",
    "testconnect.garena.com": "testconnect.txt",
    "digitalmarketingarena.com": "digitalmarketing.txt",
    "level.garena.com": "level.txt",
    "doithegarena.com": "doithe.txt",
    "energy.garena.com": "energy.txt",
    "nhiemvu.lienminh.garena.vn": "nhiemvu.txt",
    "hotro.garena.vn": "hotro.txt",
    "security.garena.com": "security.txt",
    "platform.garena.vn": "platform.txt",
    "intl.garena.com": "intl.txt",
    "honredeem.garena.com": "honredeem.txt",
    "garena-mena.zendesk.com": "mena.txt",
    "ffsoporte.garena.com": "ffsoporte.txt"
}

class VZADatabase:
    def __init__(self, db_path="vza_database.db"):
        self.db_path = db_path
        
    async def init_db(self):
        """Initialize database tables"""
        async with aiosqlite.connect(self.db_path) as db:
            # Users table
            await db.execute('''
                CREATE TABLE IF NOT EXISTS users (
                    user_id INTEGER PRIMARY KEY,
                    username TEXT,
                    first_name TEXT,
                    joined_date TEXT,
                    tokens_used INTEGER DEFAULT 0,
                    total_gen INTEGER DEFAULT 0,
                    referral_code TEXT UNIQUE,
                    referred_by INTEGER,
                    referral_count INTEGER DEFAULT 0,
                    is_premium INTEGER DEFAULT 0
                )
            ''')
            
            # Tokens table
            await db.execute('''
                CREATE TABLE IF NOT EXISTS tokens (
                    token TEXT PRIMARY KEY,
                    domain TEXT,
                    created_by INTEGER,
                    created_at TEXT,
                    expires_at TEXT,
                    is_used INTEGER DEFAULT 0,
                    used_by INTEGER,
                    max_uses INTEGER DEFAULT 1
                )
            ''')
            
            # Generate history
            await db.execute('''
                CREATE TABLE IF NOT EXISTS gen_history (
                    id INTEGER PRIMARY KEY AUTOINCREMENT,
                    user_id INTEGER,
                    domain TEXT,
                    account TEXT,
                    generated_at TEXT
                )
            ''')
            
            # Admin logs
            await db.execute('''
                CREATE TABLE IF NOT EXISTS admin_logs (
                    id INTEGER PRIMARY KEY AUTOINCREMENT,
                    admin_id INTEGER,
                    action TEXT,
                    details TEXT,
                    timestamp TEXT
                )
            ''')
            
            await db.commit()
    
    async def add_user(self, user_id: int, username: str, first_name: str, referral_code: str = None):
        """Add new user to database"""
        async with aiosqlite.connect(self.db_path) as db:
            await db.execute(
                'INSERT OR IGNORE INTO users (user_id, username, first_name, joined_date, referral_code) VALUES (?, ?, ?, ?, ?)',
                (user_id, username, first_name, datetime.now().isoformat(), referral_code)
            )
            await db.commit()
    
    async def get_user(self, user_id: int):
        """Get user info"""
        async with aiosqlite.connect(self.db_path) as db:
            cursor = await db.execute('SELECT * FROM users WHERE user_id = ?', (user_id,))
            return await cursor.fetchone()
    
    async def update_user_stats(self, user_id: int, gen_count: int = 0):
        """Update user generation stats"""
        async with aiosqlite.connect(self.db_path) as db:
            await db.execute(
                'UPDATE users SET total_gen = total_gen + ? WHERE user_id = ?',
                (gen_count, user_id)
            )
            await db.commit()
    
    async def generate_referral_code(self, user_id: int) -> str:
        """Generate unique referral code"""
        code = f"VZA{user_id}{random.randint(1000, 9999)}"
        async with aiosqlite.connect(self.db_path) as db:
            await db.execute(
                'UPDATE users SET referral_code = ? WHERE user_id = ?',
                (code, user_id)
            )
            await db.commit()
        return code
    
    async def process_referral(self, referrer_code: str, new_user_id: int):
        """Process referral"""
        async with aiosqlite.connect(self.db_path) as db:
            # Find referrer
            cursor = await db.execute('SELECT user_id FROM users WHERE referral_code = ?', (referrer_code,))
            referrer = await cursor.fetchone()
            
            if referrer:
                referrer_id = referrer[0]
                # Update referrer stats
                await db.execute(
                    'UPDATE users SET referral_count = referral_count + 1 WHERE user_id = ?',
                    (referrer_id,)
                )
                # Update new user
                await db.execute(
                    'UPDATE users SET referred_by = ? WHERE user_id = ?',
                    (referrer_id, new_user_id)
                )
                await db.commit()
                return referrer_id
        return None
    
    async def get_referral_stats(self, user_id: int):
        """Get user's referral statistics"""
        async with aiosqlite.connect(self.db_path) as db:
            cursor = await db.execute(
                'SELECT referral_code, referral_count FROM users WHERE user_id = ?',
                (user_id,)
            )
            return await cursor.fetchone()
    
    async def add_token(self, token: str, domain: str, created_by: int, expires_hours: int, max_uses: int = 1):
        """Add new token to database"""
        async with aiosqlite.connect(self.db_path) as db:
            await db.execute(
                'INSERT INTO tokens (token, domain, created_by, created_at, expires_at, max_uses) VALUES (?, ?, ?, ?, ?, ?)',
                (token, domain, created_by, datetime.now().isoformat(), 
                 (datetime.now() + timedelta(hours=expires_hours)).isoformat(), max_uses)
            )
            await db.commit()
    
    async def validate_token(self, token: str, domain: str = None):
        """Validate token"""
        async with aiosqlite.connect(self.db_path) as db:
            if domain:
                cursor = await db.execute(
                    'SELECT * FROM tokens WHERE token = ? AND domain = ? AND is_used < max_uses AND expires_at > ?',
                    (token, domain, datetime.now().isoformat())
                )
            else:
                cursor = await db.execute(
                    'SELECT * FROM tokens WHERE token = ? AND is_used < max_uses AND expires_at > ?',
                    (token, datetime.now().isoformat())
                )
            return await cursor.fetchone()
    
    async def use_token(self, token: str, user_id: int):
        """Mark token as used"""
        async with aiosqlite.connect(self.db_path) as db:
            await db.execute(
                'UPDATE tokens SET is_used = is_used + 1, used_by = ? WHERE token = ?',
                (user_id, token)
            )
            await db.commit()
    
    async def log_admin_action(self, admin_id: int, action: str, details: str):
        """Log admin actions"""
        async with aiosqlite.connect(self.db_path) as db:
            await db.execute(
                'INSERT INTO admin_logs (admin_id, action, details, timestamp) VALUES (?, ?, ?, ?)',
                (admin_id, action, details, datetime.now().isoformat())
            )
            await db.commit()
    
    async def add_gen_history(self, user_id: int, domain: str, account: str):
        """Add generation to history"""
        async with aiosqlite.connect(self.db_path) as db:
            await db.execute(
                'INSERT INTO gen_history (user_id, domain, account, generated_at) VALUES (?, ?, ?, ?)',
                (user_id, domain, account, datetime.now().isoformat())
            )
            await db.commit()

class DomainManager:
    def __init__(self, domains_folder: str = "domains"):
        self.domains_folder = Path(domains_folder)
        self.domains_folder.mkdir(exist_ok=True)
    
    def get_domain_file(self, domain: str) -> Path:
        """Get the file path for a domain"""
        filename = DOMAIN_MAPPING.get(domain)
        if not filename:
            return None
        return self.domains_folder / filename
    
    def get_accounts(self, domain: str, count: int = 1) -> List[str]:
        """Get accounts from domain file"""
        filepath = self.get_domain_file(domain)
        if not filepath or not filepath.exists():
            return []
        
        with open(filepath, 'r') as f:
            accounts = [line.strip() for line in f if line.strip()]
        
        if not accounts:
            return []
        
        # Get requested accounts
        selected = accounts[:min(count, len(accounts))]
        remaining = accounts[min(count, len(accounts)):]
        
        # Save remaining accounts
        with open(filepath, 'w') as f:
            f.write('\n'.join(remaining) + ('\n' if remaining else ''))
        
        return selected
    
    def add_accounts(self, domain: str, accounts: List[str]) -> int:
        """Add accounts to domain file"""
        filepath = self.get_domain_file(domain)
        if not filepath:
            return 0
        
        count = 0
        with open(filepath, 'a') as f:
            for account in accounts:
                if account.strip():
                    f.write(f"{account.strip()}\n")
                    count += 1
        
        return count
    
    def get_domain_stats(self, domain: str = None) -> dict:
        """Get stats for domain(s)"""
        if domain:
            filepath = self.get_domain_file(domain)
            if filepath and filepath.exists():
                with open(filepath, 'r') as f:
                    accounts = [line for line in f if line.strip()]
                return {domain: len(accounts)}
            return {domain: 0}
        
        stats = {}
        for domain_name in DOMAIN_MAPPING:
            filepath = self.get_domain_file(domain_name)
            if filepath and filepath.exists():
                with open(filepath, 'r') as f:
                    accounts = [line for line in f if line.strip()]
                stats[domain_name] = len(accounts)
            else:
                stats[domain_name] = 0
        
        return stats
    
    def bulk_add_from_text(self, domain: str, text: str) -> int:
        """Bulk add accounts from text (email:pass format, one per line)"""
        accounts = text.strip().split('\n')
        return self.add_accounts(domain, accounts)

# Initialize managers
db = VZADatabase()
domain_manager = DomainManager(DOMAINS_FOLDER)

# ===== BOT HANDLERS =====

async def start(update: Update, context: ContextTypes.DEFAULT_TYPE):
    """Start command"""
    user = update.effective_user
    args = context.args
    
    # Add user to database
    await db.add_user(user.id, user.username or "None", user.first_name)
    
    # Check for referral
    if args and args[0].startswith('ref_'):
        referral_code = args[0][4:]  # Remove 'ref_' prefix
        referrer_id = await db.process_referral(referral_code, user.id)
        if referrer_id:
            await context.bot.send_message(
                chat_id=referrer_id,
                text=f"🎉 *New Referral!*\nUser {user.first_name} joined using your referral link!",
                parse_mode=ParseMode.MARKDOWN
            )
    
    # Generate referral code if not exists
    user_data = await db.get_user(user.id)
    if user_data and not user_data[5]:  # referral_code is index 5
        referral_code = await db.generate_referral_code(user.id)
    else:
        referral_code = user_data[5] if user_data else None
    
    welcome_msg = (
        f"🌟 *Welcome to VZA Bot!* 🌟\n\n"
        f"👤 User: {user.first_name}\n"
        f"🆔 ID: `{user.id}`\n\n"
        f"🔐 Get access token from admin to use the bot.\n"
        f"📋 Use /domains to see available domains\n"
        f"🎫 Use /token <your_token> to activate access\n"
        f"👥 Use /referral to get your referral link\n"
        f"ℹ️ Use /help for more information"
    )
    
    keyboard = [
        [InlineKeyboardButton("📋 View Domains", callback_data="domains")],
        [InlineKeyboardButton("👥 My Referral", callback_data="myreferral")],
        [InlineKeyboardButton("ℹ️ Help", callback_data="help")]
    ]
    reply_markup = InlineKeyboardMarkup(keyboard)
    
    await update.message.reply_text(
        welcome_msg,
        parse_mode=ParseMode.MARKDOWN,
        reply_markup=reply_markup
    )

async def help_command(update: Update, context: ContextTypes.DEFAULT_TYPE):
    """Help command"""
    help_msg = (
        "*🔰 VZA BOT COMMANDS*\n\n"
        "*User Commands:*\n"
        "🔹 /start - Start the bot\n"
        "🔹 /domains - View available domains\n"
        "🔹 /token <token> - Activate your access token\n"
        "🔹 /gen <domain> - Generate accounts\n"
        "🔹 /referral - Get your referral link\n"
        "🔹 /mystats - View your statistics\n"
        "🔹 /help - Show this help message\n\n"
        "*Admin Commands:*\n"
        "🔸 /admin - Admin panel\n"
        "🔸 /gentoken <domain> <hours> - Generate access token\n"
        "🔸 /addacc <domain> <email:pass> - Add single account\n"
        "🔸 /bulkadd <domain> - Bulk add accounts (paste format)\n"
        "🔸 /stats <domain> - View domain stats\n"
        "🔸 /allstats - All domains stats\n"
        "🔸 /tokens - List all active tokens\n"
        "🔸 /revoke <token> - Revoke a token\n"
        "🔸 /broadcast <message> - Broadcast to all users\n"
        "🔸 /cleandomain <domain> - Clear all accounts in domain\n"
        "🔸 /backup <domain> - Backup domain accounts\n\n"
        "📞 Contact admin for access tokens @ZavCloudZv\n"
        "👥 Earn rewards by referring friends!"
    )
    
    await update.message.reply_text(help_msg, parse_mode=ParseMode.MARKDOWN)

async def referral_command(update: Update, context: ContextTypes.DEFAULT_TYPE):
    """Get referral link"""
    user_id = update.effective_user.id
    stats = await db.get_referral_stats(user_id)
    
    if not stats or not stats[0]:
        await db.generate_referral_code(user_id)
        stats = await db.get_referral_stats(user_id)
    
    referral_code = stats[0]
    referral_count = stats[1]
    bot_username = context.bot.username
    referral_link = f"https://t.me/{bot_username}?start=ref_{referral_code}"
    
    msg = (
        "*👥 YOUR REFERRAL INFO*\n\n"
        f"🔗 Referral Link:\n`{referral_link}`\n\n"
        f"📊 Total Referrals: {referral_count}\n\n"
        f"💎 Share your link to earn rewards!\n"
        f"Each referral gives you bonus generations."
    )
    
    keyboard = [[InlineKeyboardButton("📤 Share Link", url=f"https://t.me/share/url?url={referral_link}&text=Join%20VZA%20Bot%20for%20free%20accounts!")]]
    reply_markup = InlineKeyboardMarkup(keyboard)
    
    await update.message.reply_text(msg, parse_mode=ParseMode.MARKDOWN, reply_markup=reply_markup)

async def my_stats(update: Update, context: ContextTypes.DEFAULT_TYPE):
    """View user stats"""
    user_id = update.effective_user.id
    user_data = await db.get_user(user_id)
    
    if user_data:
        stats_msg = (
            "*📊 YOUR STATISTICS*\n\n"
            f"👤 User: {user_data[2]}\n"
            f"🆔 ID: `{user_data[0]}`\n"
            f"📅 Joined: {user_data[3][:10]}\n"
            f"🎫 Tokens Used: {user_data[4]}\n"
            f"🎁 Total Generated: {user_data[5]}\n"
            f"👥 Referrals: {user_data[7]}\n"
            f"💎 Premium: {'✅ Yes' if user_data[8] else '❌ No'}"
        )
        await update.message.reply_text(stats_msg, parse_mode=ParseMode.MARKDOWN)

async def domains_list(update: Update, context: ContextTypes.DEFAULT_TYPE):
    """List all available domains"""
    domains_chunks = []
    current_chunk = "*📋 AVAILABLE DOMAINS*\n\n"
    
    for i, domain in enumerate(DOMAIN_MAPPING.keys(), 1):
        # Get count
        filepath = domain_manager.get_domain_file(domain)
        count = 0
        if filepath and filepath.exists():
            with open(filepath, 'r') as f:
                count = len([line for line in f if line.strip()])
        
        domain_line = f"{i}. `{domain}` ({count} accs)\n"
        if len(current_chunk + domain_line) > 4000:
            domains_chunks.append(current_chunk)
            current_chunk = domain_line
        else:
            current_chunk += domain_line
    
    domains_chunks.append(current_chunk)
    
    for chunk in domains_chunks:
        await update.message.reply_text(chunk, parse_mode=ParseMode.MARKDOWN)

async def token_activate(update: Update, context: ContextTypes.DEFAULT_TYPE):
    """Activate access token"""
    if len(context.args) < 1:
        await update.message.reply_text("❌ Usage: /token <your_token>")
        return
    
    token = context.args[0]
    user_id = update.effective_user.id
    
    token_data = await db.validate_token(token)
    
    if token_data:
        await db.use_token(token, user_id)
        
        # Update user stats
        async with aiosqlite.connect(db.db_path) as db_conn:
            await db_conn.execute(
                'UPDATE users SET tokens_used = tokens_used + 1 WHERE user_id = ?',
                (user_id,)
            )
            await db_conn.commit()
        
        expiry = datetime.fromisoformat(token_data[4]).strftime("%Y-%m-%d %H:%M")
        
        await update.message.reply_text(
            f"✅ *Token Activated!*\n\n"
            f"🌐 Domain: {token_data[1]}\n"
            f"⏰ Valid until: {expiry}\n"
            f"🎫 Uses left: {token_data[6] - token_data[5]}\n\n"
            f"Use /gen {token_data[1]} to get accounts.",
            parse_mode=ParseMode.MARKDOWN
        )
    else:
        await update.message.reply_text("❌ Invalid or expired token!")

async def generate_accounts(update: Update, context: ContextTypes.DEFAULT_TYPE):
    """Generate accounts"""
    if len(context.args) < 1:
        await update.message.reply_text("❌ Usage: /gen <domain>")
        return
    
    domain = context.args[0]
    user_id = update.effective_user.id
    
    if domain not in DOMAIN_MAPPING:
        await update.message.reply_text(f"❌ Invalid domain: {domain}")
        return
    
    # Get accounts
    accounts = domain_manager.get_accounts(domain)
    
    if not accounts:
        await update.message.reply_text(
            f"❌ *No accounts available for {domain}*\n\n"
            f"📢 The domain is empty. Please wait for admin to refill.",
            parse_mode=ParseMode.MARKDOWN
        )
        return
    
    # Update user stats
    await db.update_user_stats(user_id, len(accounts))
    
    # Log generation
    for account in accounts:
        await db.add_gen_history(user_id, domain, account)
    
    # Send accounts
    await update.message.reply_text(
        f"✅ *Generated {len(accounts)} account(s) from {domain}*\n",
        parse_mode=ParseMode.MARKDOWN
    )
    
    for account in accounts:
        await update.message.reply_text(
            f"🎁 `{account}`",
            parse_mode=ParseMode.MARKDOWN
        )

async def button_handler(update: Update, context: ContextTypes.DEFAULT_TYPE):
    """Handle button clicks"""
    query = update.callback_query
    await query.answer()
    
    if query.data == "domains":
        await domains_list(query, context)
    elif query.data == "help":
        await help_command(query, context)
    elif query.data == "myreferral":
        await referral_command(query, context)

# ===== ADMIN HANDLERS =====

def admin_only(func):
    """Decorator for admin-only commands"""
    async def wrapper(update: Update, context: ContextTypes.DEFAULT_TYPE):
        if update.effective_user.id not in ADMIN_IDS:
            await update.message.reply_text("⛔ Access denied! Admins only.")
            return
        return await func(update, context)
    return wrapper

@admin_only
async def admin_panel(update: Update, context: ContextTypes.DEFAULT_TYPE):
    """Admin panel"""
    admin_msg = (
        "*⚡ VZA ADMIN PANEL ⚡*\n\n"
        "*Token Management:*\n"
        "🔹 /gentoken <domain> <hours> [max_uses]\n"
        "🔹 /tokens - List all tokens\n"
        "🔹 /revoke <token> - Revoke token\n\n"
        "*Account Management:*\n"
        "🔹 /addacc <domain> <email:pass> - Add single account\n"
        "🔹 /bulkadd <domain> - Bulk add accounts\n"
        "🔹 /stats <domain> - Check domain stats\n"
        "🔹 /allstats - All domains stats\n"
        "🔹 /cleandomain <domain> - Clear domain\n"
        "🔹 /backup <domain> - Backup domain\n\n"
        "*User Management:*\n"
        "🔹 /userinfo <user_id> - View user info\n"
        "🔹 /setpremium <user_id> - Set premium status\n"
        "🔹 /broadcast <message> - Message all users"
    )
    
    keyboard = [
        [InlineKeyboardButton("📊 All Stats", callback_data="admin_stats"),
         InlineKeyboardButton("🔑 Tokens", callback_data="admin_tokens")],
        [InlineKeyboardButton("📢 Broadcast", callback_data="admin_broadcast")]
    ]
    reply_markup = InlineKeyboardMarkup(keyboard)
    
    await update.message.reply_text(admin_msg, parse_mode=ParseMode.MARKDOWN, reply_markup=reply_markup)

@admin_only
async def generate_token(update: Update, context: ContextTypes.DEFAULT_TYPE):
    """Generate access token"""
    if len(context.args) < 1:
        await update.message.reply_text(
            "❌ Usage: /gentoken <domain> <hours> [max_uses]\n"
            "Example: /gentoken mobilelegends.com 24 5"
        )
        return
    
    domain = context.args[0]
    hours = int(context.args[1]) if len(context.args) > 1 else 24
    max_uses = int(context.args[2]) if len(context.args) > 2 else 1
    
    if domain not in DOMAIN_MAPPING:
        await update.message.reply_text(f"❌ Invalid domain: {domain}")
        return
    
    token = 'VZA-' + ''.join(random.choices(string.ascii_uppercase + string.digits, k=16))
    
    await db.add_token(token, domain, update.effective_user.id, hours, max_uses)
    await db.log_admin_action(update.effective_user.id, "generate_token", f"Token: {token}, Domain: {domain}")
    
    await update.message.reply_text(
        f"✅ *Token Generated!*\n\n"
        f"🔑 Token: `{token}`\n"
        f"🌐 Domain: {domain}\n"
        f"⏰ Expires: {hours} hours\n"
        f"🎫 Max Uses: {max_uses}\n\n"
        f"Share this token with user to access the bot.",
        parse_mode=ParseMode.MARKDOWN
    )

@admin_only
async def add_account(update: Update, context: ContextTypes.DEFAULT_TYPE):
    """Add single account to domain"""
    if len(context.args) < 2:
        await update.message.reply_text("❌ Usage: /addacc <domain> <email:password>")
        return
    
    domain = context.args[0]
    account = ' '.join(context.args[1:])
    
    if domain not in DOMAIN_MAPPING:
        await update.message.reply_text(f"❌ Invalid domain: {domain}")
        return
    
    count = domain_manager.add_accounts(domain, [account])
    await db.log_admin_action(update.effective_user.id, "add_account", f"Domain: {domain}, Account added")
    
    if count > 0:
        await update.message.reply_text(f"✅ Account added to {domain}")
    else:
        await update.message.reply_text(f"❌ Failed to add account")

@admin_only
async def bulk_add_accounts(update: Update, context: ContextTypes.DEFAULT_TYPE):
    """Bulk add accounts to domain"""
    if len(context.args) < 1:
        await update.message.reply_text(
            "❌ Usage: /bulkadd <domain>\n"
            "Then send the accounts in format:\n"
            "email1:pass1\n"
            "email2:pass2\n"
            "..."
        )
        return
    
    domain = context.args[0]
    
    if domain not in DOMAIN_MAPPING:
        await update.message.reply_text(f"❌ Invalid domain: {domain}")
        return
    
    # Store domain in user_data for next message
    context.user_data['bulk_add_domain'] = domain
    
    await update.message.reply_text(
        f"📝 *Bulk Add to {domain}*\n\n"
        f"Send the accounts now in format:\n"
        f"`email:password` (one per line)\n\n"
        f"Send /cancel to abort.",
        parse_mode=ParseMode.MARKDOWN
    )

async def handle_bulk_add(update: Update, context: ContextTypes.DEFAULT_TYPE):
    """Handle bulk add message"""
    if 'bulk_add_domain' not in context.user_data:
        return
    
    domain = context.user_data['bulk_add_domain']
    text = update.message.text
    
    if text == '/cancel':
        del context.user_data['bulk_add_domain']
        await update.message.reply_text("❌ Bulk add cancelled.")
        return
    
    count = domain_manager.bulk_add_from_text(domain, text)
    await db.log_admin_action(update.effective_user.id, "bulk_add", f"Domain: {domain}, Count: {count}")
    
    del context.user_data['bulk_add_domain']
    await update.message.reply_text(f"✅ Added {count} accounts to {domain}")

@admin_only
async def domain_stats(update: Update, context: ContextTypes.DEFAULT_TYPE):
    """View domain stats"""
    if len(context.args) < 1:
        await update.message.reply_text("❌ Usage: /stats <domain>")
        return
    
    domain = context.args[0]
    stats = domain_manager.get_domain_stats(domain)
    count = stats.get(domain, 0)
    
    await update.message.reply_text(
        f"📊 *Domain Stats: {domain}*\n"
        f"📁 Accounts Available: {count}",
        parse_mode=ParseMode.MARKDOWN
    )

@admin_only
async def all_stats(update: Update, context: ContextTypes.DEFAULT_TYPE):
    """View all domain stats"""
    stats = domain_manager.get_domain_stats()
    
    stats_msg = "*📊 ALL DOMAIN STATISTICS*\n\n"
    total = 0
    
    for domain, count in stats.items():
        stats_msg += f"📁 `{domain}`: {count} accs\n"
        total += count
    
    stats_msg += f"\n📈 *Total Accounts: {total}*"
    
    # Split if too long
    if len(stats_msg) > 4000:
        parts = [stats_msg[i:i+4000] for i in range(0, len(stats_msg), 4000)]
        for part in parts:
            await update.message.reply_text(part, parse_mode=ParseMode.MARKDOWN)
    else:
        await update.message.reply_text(stats_msg, parse_mode=ParseMode.MARKDOWN)

@admin_only
async def list_tokens(update: Update, context: ContextTypes.DEFAULT_TYPE):
    """List all active tokens"""
    async with aiosqlite.connect(db.db_path) as db_conn:
        cursor = await db_conn.execute(
            'SELECT * FROM tokens WHERE is_used < max_uses AND expires_at > ?',
            (datetime.now().isoformat(),)
        )
        tokens = await cursor.fetchall()
    
    if not tokens:
        await update.message.reply_text("No active tokens.")
        return
    
    tokens_msg = "*🔑 ACTIVE TOKENS*\n\n"
    
    for token_data in tokens:
        expiry = datetime.fromisoformat(token_data[4])
        uses_left = token_data[6] - token_data[5]
        tokens_msg += (
            f"🔹 `{token_data[0]}`\n"
            f"   Domain: {token_data[1]}\n"
            f"   Expires: {expiry.strftime('%Y-%m-%d %H:%M')}\n"
            f"   Uses Left: {uses_left}/{token_data[6]}\n\n"
        )
    
    if len(tokens_msg) > 4000:
        parts = [tokens_msg[i:i+4000] for i in range(0, len(tokens_msg), 4000)]
        for part in parts:
            await update.message.reply_text(part, parse_mode=ParseMode.MARKDOWN)
    else:
        await update.message.reply_text(tokens_msg, parse_mode=ParseMode.MARKDOWN)

@admin_only
async def revoke_token(update: Update, context: ContextTypes.DEFAULT_TYPE):
    """Revoke a token"""
    if len(context.args) < 1:
        await update.message.reply_text("❌ Usage: /revoke <token>")
        return
    
    token = context.args[0]
    
    async with aiosqlite.connect(db.db_path) as db_conn:
        await db_conn.execute('DELETE FROM tokens WHERE token = ?', (token,))
        await db_conn.commit()
    
    await db.log_admin_action(update.effective_user.id, "revoke_token", f"Token: {token}")
    await update.message.reply_text(f"✅ Token revoked: {token}")

@admin_only
async def clear_domain(update: Update, context: ContextTypes.DEFAULT_TYPE):
    """Clear all accounts in a domain"""
    if len(context.args) < 1:
        await update.message.reply_text("❌ Usage: /cleandomain <domain>")
        return
    
    domain = context.args[0]
    filepath = domain_manager.get_domain_file(domain)
    
    if filepath and filepath.exists():
        with open(filepath, 'w') as f:
            f.write('')
        
        await db.log_admin_action(update.effective_user.id, "clear_domain", f"Domain: {domain}")
        await update.message.reply_text(f"✅ Cleared all accounts from {domain}")
    else:
        await update.message.reply_text(f"❌ Domain file not found")

@admin_only
async def backup_domain(update: Update, context: ContextTypes.DEFAULT_TYPE):
    """Backup domain accounts"""
    if len(context.args) < 1:
        await update.message.reply_text("❌ Usage: /backup <domain>")
        return
    
    domain = context.args[0]
    filepath = domain_manager.get_domain_file(domain)
    
    if filepath and filepath.exists():
        with open(filepath, 'r') as f:
            content = f.read()
        
        await update.message.reply_document(
            document=content.encode(),
            filename=f"backup_{domain}_{datetime.now().strftime('%Y%m%d_%H%M%S')}.txt",
            caption=f"📦 Backup of {domain}"
        )
        
        await db.log_admin_action(update.effective_user.id, "backup_domain", f"Domain: {domain}")
    else:
        await update.message.reply_text(f"❌ No accounts found for {domain}")

@admin_only
async def broadcast(update: Update, context: ContextTypes.DEFAULT_TYPE):
    """Broadcast message to all users"""
    if len(context.args) < 1:
        await update.message.reply_text("❌ Usage: /broadcast <message>")
        return
    
    message = ' '.join(context.args)
    
    async with aiosqlite.connect(db.db_path) as db_conn:
        cursor = await db_conn.execute('SELECT user_id FROM users')
        users = await cursor.fetchall()
    
    success = 0
    failed = 0
    
    for user in users:
        try:
            await context.bot.send_message(
                chat_id=user[0],
                text=f"📢 *BROADCAST*\n\n{message}",
                parse_mode=ParseMode.MARKDOWN
            )
            success += 1
        except:
            failed += 1
    
    await update.message.reply_text(
        f"✅ Broadcast sent!\n"
        f"Success: {success}\n"
        f"Failed: {failed}"
    )

@admin_only
async def user_info(update: Update, context: ContextTypes.DEFAULT_TYPE):
    """Get user info"""
    if len(context.args) < 1:
        await update.message.reply_text("❌ Usage: /userinfo <user_id>")
        return
    
    user_id = int(context.args[0])
    user_data = await db.get_user(user_id)
    
    if user_data:
        info_msg = (
            f"*👤 USER INFO*\n\n"
            f"ID: `{user_data[0]}`\n"
            f"Username: @{user_data[1]}\n"
            f"Name: {user_data[2]}\n"
            f"Joined: {user_data[3][:10]}\n"
            f"Tokens Used: {user_data[4]}\n"
            f"Total Gen: {user_data[5]}\n"
            f"Referral Code: `{user_data[6]}`\n"
            f"Referred By: {user_data[7] or 'None'}\n"
            f"Referral Count: {user_data[8]}\n"
            f"Premium: {'Yes' if user_data[9] else 'No'}"
        )
        await update.message.reply_text(info_msg, parse_mode=ParseMode.MARKDOWN)
    else:
        await update.message.reply_text("❌ User not found")

@admin_only
async def set_premium(update: Update, context: ContextTypes.DEFAULT_TYPE):
    """Set user premium status"""
    if len(context.args) < 1:
        await update.message.reply_text("❌ Usage: /setpremium <user_id>")
        return
    
    user_id = int(context.args[0])
    
    async with aiosqlite.connect(db.db_path) as db_conn:
        await db_conn.execute(
            'UPDATE users SET is_premium = 1 WHERE user_id = ?',
            (user_id,)
        )
        await db_conn.commit()
    
    await update.message.reply_text(f"✅ User {user_id} is now premium!")
    await db.log_admin_action(update.effective_user.id, "set_premium", f"User: {user_id}")

async def error_handler(update: Update, context: ContextTypes.DEFAULT_TYPE):
    """Error handler"""
    print(f"Error: {context.error}")
    if update:
        await update.message.reply_text("❌ An error occurred. Please try again.")

async def main():
    """Main function"""
    try:
        # Initialize database
        await db.init_db()
        print("✅ Database initialized")
        
        # Create domains folder
        Path(DOMAINS_FOLDER).mkdir(exist_ok=True)
        print(f"✅ Domains folder ready: {DOMAINS_FOLDER}")
        
        # Create application
        application = Application.builder().token(BOT_TOKEN).build()
        print("✅ Bot application created")
        
        # User commands
        application.add_handler(CommandHandler("start", start))
        application.add_handler(CommandHandler("help", help_command))
        application.add_handler(CommandHandler("domains", domains_list))
        application.add_handler(CommandHandler("token", token_activate))
        application.add_handler(CommandHandler("gen", generate_accounts))
        application.add_handler(CommandHandler("referral", referral_command))
        application.add_handler(CommandHandler("mystats", my_stats))
        
        # Admin commands
        application.add_handler(CommandHandler("admin", admin_panel))
        application.add_handler(CommandHandler("gentoken", generate_token))
        application.add_handler(CommandHandler("addacc", add_account))
        application.add_handler(CommandHandler("bulkadd", bulk_add_accounts))
        application.add_handler(CommandHandler("stats", domain_stats))
        application.add_handler(CommandHandler("allstats", all_stats))
        application.add_handler(CommandHandler("tokens", list_tokens))
        application.add_handler(CommandHandler("revoke", revoke_token))
        application.add_handler(CommandHandler("cleandomain", clear_domain))
        application.add_handler(CommandHandler("backup", backup_domain))
        application.add_handler(CommandHandler("broadcast", broadcast))
        application.add_handler(CommandHandler("userinfo", user_info))
        application.add_handler(CommandHandler("setpremium", set_premium))
        
        # Message handlers
        application.add_handler(MessageHandler(filters.TEXT & ~filters.COMMAND, handle_bulk_add))
        
        # Callback query handler
        application.add_handler(CallbackQueryHandler(button_handler))
        
        # Error handler
        application.add_error_handler(error_handler)
        
        print("✅ All handlers added")
        print("🚀 Bot is starting...")
        
        # Start bot with error handling
        await application.run_polling(drop_pending_updates=True)
        
    except Exception as e:
        print(f"❌ Main error: {e}")
        # Keep trying to restart
        await asyncio.sleep(5)
        await main()

if __name__ == "__main__":
    print("🤖 VZA Bot initializing...")
    asyncio.run(main())