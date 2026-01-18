import requests
import json
import logging
from time import sleep
from tqdm import tqdm

logging.basicConfig(level=logging.INFO, format='%(asctime)s [%(levelname)s]: %(message)s')

#1. Получить картинки кошек по API с сайта cataas.com с текстом. 
text = input("Введите текст для картинки: ")
url = f'https://cataas.com/cat/cute/says/{text}'
logging.info(f"Получаю картинку по адресу: {url}")
response = requests.get(url)

#2. Сохранить json файл с информацией о размере файла картинки в json-файл
logging.info("Сохраняю размер файла в Content-Length.json")
with open('Content-Length.json', 'w') as file:
    json.dump({
        'Content-Length' : response.headers['Content-Length']
    }, file)

#3. Создать папку на ЯД. Название папки должно совпадать с названием вашей группы в Нетологии
token = input('Введите токен: ')
headers = {
    "Authorization": token
}
folder_url = 'https://cloud-api.yandex.net/v1/disk/resources?path=PYAPI-142'
logging.info("Создаю папку на Яндекс.Диске")
folder_response = requests.put(folder_url, headers=headers)

#Выложить картинку в папку на ЯД
upload_url = f'https://cloud-api.yandex.net/v1/disk/resources/upload?url={url}&path=PYAPI-142/{text}'
logging.info("Начата выгрузка картинки на Яндекс.Диск")
for _ in tqdm(range(10), desc="Процесс выгрузки"):
    sleep(0.5)
requests.post(upload_url, headers = headers)

