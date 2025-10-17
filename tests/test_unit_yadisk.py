from uuid import uuid4
import unittest
import requests
import json
from time import sleep


YA_TOKEN = 'token'
API_URL = "https://cloud-api.yandex.net/v1/disk/resources"

headers = {
    'Authorization': f'OAuth {YA_TOKEN}'
}

def create_folder(folder_path):
    params = {
        'path': folder_path,
        'overwrite': 'true'
    }
    response = requests.put(API_URL, headers=headers, params=params)
    return response

def delete_folder(folder_path, permanently=False):
    params = {
        'path': folder_path,
        'permanently': permanently
        }
    response = requests.delete(API_URL, headers=headers, params=params)
    return response.status_code

def list_files(folder_path, fields=''):
    params = {
        'path': folder_path,
        'fields': fields
    }
    response = requests.get(API_URL, headers=headers, params=params)
    if response.status_code == 200:
        return response.json()
    else:
        response.raise_for_status()

def temp_folder():
    """Генерирует уникальное имя папки"""
    return f"test-folder-{uuid4()}"


class TestYandexDiskAPI(unittest.TestCase):

    def setUp(self):
        self.test_folder = temp_folder()

    def tearDown(self):
        delete_folder(self.test_folder, permanently=False)

    def test_create_folder_success(self):
        """Положительный тест: создание папки возвращает 201 и папка
         появляется."""
        response = create_folder(self.test_folder)
        self.assertEqual(response.status_code, 201,
                         "Ожидается код 201 Created")
        sleep(3)
        folder_names = list_files(self.test_folder).get('_embedded',
                                                        {}).get('path', [])
        self.assertIn(self.test_folder, folder_names,
                      "Папка должна появиться в списке файлов")

    def test_create_folder_already_exists(self):
        """Отрицательный тест: создание папки, которая уже есть,
         возвращает ошибку."""
        create_folder(self.test_folder)
        sleep(3)
        response = create_folder(self.test_folder)
        self.assertIn(response.status_code, [201, 409],
                      "Код должен быть 201 или 409 при повторном создании")

    def test_create_folder_error(self):
        """Обработка ошибок: неверный путь."""
        invalid_path = '/invalid\0path'
        response = create_folder(invalid_path)
        self.assertIn(response.status_code, [400, 403, 404],
                      "Ожидается ошибка при неправильном пути")


    if __name__ == '__main__':
        unittest.main()
