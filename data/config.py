# environs kutubxonasidan foydalanish
from environs import Env

env = Env()    # Env obyektini yaratamiz
env.read_env() # .env fayl ichidagi o'zgaruvchilarni o‘qiymiz

# Bot konfiguratsiyasi uchun sozlamalar
BOT_TOKEN = env.str("BOT_TOKEN", default="")  # Bot tokeni
ADMINS = env.list("ADMINS", default=[])  # Adminlar ro‘yxati

# Server konfiguratsiyasi uchun sozlamalar
IP = env.str("IP", default="127.0.0.1")  # Xosting IP manzili
