import unittest
from unittest.mock import patch

import app_old
from app_old import (
    get_all_doc_owners_names, check_document_existance, get_doc_owner_name,
    get_doc_shelf, delete_doc, show_all_docs_info, add_new_doc
)


class TestAppOld(unittest.TestCase):

    def test_get_all_doc_owners_names(self):
        expected = {'Василий Гупкин', 'Геннадий Покемонов', 'Аристарх Павлов'}
        resalt = get_all_doc_owners_names()
        self.assertTrue(expected.issubset(resalt))

    def test_check_document_existance(self):
        params = (
            ('2207 876234', True),
            ('11-2', True),
            ('10006', True),
            ('5455 028765', False),
        )
        for i, (user_doc_number, expected) in enumerate(params):
            with self.subTest(i):
                result = check_document_existance(user_doc_number)
                self.assertEqual(expected, result)

    def test_get_doc_owner_name(self):
        params = (
            ('2207 876234', 'Василий Гупкин'),
            ('11-2', 'Геннадий Покемонов'),
            ('10006', 'Аристарх Павлов'),
            ('5455 028765', None),
        )
        for i, (user_doc_number, expected) in enumerate(params):
            with self.subTest(i):
                with patch('builtins.input',
                           return_value=user_doc_number):
                    result = get_doc_owner_name()
                    self.assertEqual(expected, result)

    def test_get_doc_shelf(self):
        params = (
            ('2207 876234', '1'),
            ('11-2', '1'),
            ('10006', '2'),
            ('5455 028765', None),
        )
        for i, (user_doc_number, expected) in enumerate(params):
            with self.subTest(i):
                with patch('builtins.input',
                           return_value=user_doc_number):
                    result = get_doc_shelf()
                    self.assertEqual(expected, result)

    def test_show_all_docs_info(self):
        expected = {'passport "2207 876234" "Василий Гупкин"',
                    'invoice "11-2" "Геннадий Покемонов"',
                    'insurance "10006" "Аристарх Павлов"'
                    }
        resalt = show_all_docs_info()
        self.assertTrue(expected.issubset(resalt))

    def test_add_new_doc(self):
        new_doc_number = '777.10-25'
        expected = new_doc_number
        with patch('builtins.input', side_effect=[
            new_doc_number, 'report', 'Алиса Селезнёва', '7']):
            resalt = add_new_doc()
            self.assertIn(expected,app_old.directories[resalt])

    def test_delete_doc(self):
        doc_number = '777.10-25'
        expected = True
        with patch('builtins.input', return_value=doc_number):
            doc_number, resalt = delete_doc()
            self.assertEqual(expected, resalt)
