import os
from dotenv import load_dotenv
load_dotenv()
BOT_TOKEN = str(os.getenv('BOT_TOKEN'))


admins_id = [os.getenv("ADMIN_ID")]
BOT_NAME =os.getenv('BOT_NAME')
CHANNEL = os.getenv('CHANNEL')