import os
from dotenv import load_dotenv

load_dotenv()

# Bot Configuration - Direct values (dotenv ki zarurat nahi)
BOT_TOKEN = "8909584874:AAGhfQOyT3Rm7Sex5DMhcZG-gD7xQer0u7g"
ADMIN_ID = 6592003397

# Payment Configuration
UPI_ID = "chatancheats@ybl"
UPI_NAME = "Rakesh"

# Channel Info
CHANNEL_USERNAME = ""

# Plans
USER_PLANS = {
    "1": {"price": 100, "days": 1},
    "3": {"price": 300, "days": 3}, 
    "7": {"price": 600, "days": 7},
    "30": {"price": 1200, "days": 30}
}

RESELLER_PLANS = {
    "2000": {"balance": 5000},
    "3000": {"balance": 7000},
    "4000": {"balance": 10000},
    "5000": {"balance": 15000}
}