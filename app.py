import asyncio
import re
import os
from telethon import TelegramClient, events

API_ID = int(os.environ.get('API_ID', 24354372))
API_HASH = os.environ.get('API_HASH', '09b2dc404f2db3bd0b6516893a70679d')
PHONE = os.environ.get('PHONE', '+19127714955')

CHANNELS = ['@Bro9i', '@Flugerovs']

KEY_PATTERN = re.compile(r'\b(?:KUNI|FLUGERCFG)-[A-Za-z0-9]{4}-[A-Za-z0-9]{4}-[A-Za-z0-9]{6,7}\b', re.IGNORECASE)

async def main():
    print('Бот запущен! Ищу ключи...')
    client = TelegramClient('bot', API_ID, API_HASH)
    
    # ВСТАВЬТЕ КОД СЮДА (тот, что пришёл в Telegram)
    CODE = 12345  # ЗАМЕНИТЕ НА ВАШ КОД
    
       # ВСТАВЛЕН КОД 48939
    await client.start(PHONE, code_callback=lambda: 48939)
    print('✅ Авторизован!')
    
    @client.on(events.NewMessage(chats=CHANNELS))
    async def handler(event):
        text = event.message.text
        if text:
            matches = KEY_PATTERN.findall(text)
            for key in matches:
                print(f'КЛЮЧ: {key}')
    
    await client.run_until_disconnected()

asyncio.run(main())
