# coding=utf-8
# https://api.telegram.org/bot<token>/getUpdates

import requests
from utils.lector_config import config

 
class telegram_bot:
    def __init__(self, chat):
        self.configuration = {
            'telegram_token' : config.get('telegram','KEY') ,
            'telegram_chatid' : chat
        }

    def send_image(self, file , text):     
        requests.post(
            'https://api.telegram.org/bot{}/sendPhoto'.format(self.configuration['telegram_token']) , 
            data={
                'chat_id' : self.configuration['telegram_chatid'],
                'caption' : text
            },
            files={
                'photo' : (file, open(file, 'rb'))
            },
        )

    def send_document(self, file , text):     
        response = requests.post(
            'https://api.telegram.org/bot{}/sendDocument'.format(self.configuration['telegram_token']) , 
            data={
                'chat_id' : self.configuration['telegram_chatid'],
                'caption' : text
            },
            files={
                'document' : (file, open(file, 'rb'))
            },
        )

        print("Respuesta telegram")
        print(response.text)

    def send_message(self,text):
        response = requests.post(
            'https://api.telegram.org/bot{}/sendMessage'.format(self.configuration['telegram_token']) , 
            data={
                'chat_id' : self.configuration['telegram_chatid'],
                'caption' : text
            },
        )

        print("Respuesta telegram")
        print(response.text)