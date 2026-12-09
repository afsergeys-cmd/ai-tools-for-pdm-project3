import json
import io
import os
import tempfile
import unittest
from unittest.mock import patch

import app


class DispatcherTest(unittest.TestCase):
    def setUp(self):
        self.tmp = tempfile.TemporaryDirectory()
        app.DB = os.path.join(self.tmp.name, 'test.sqlite3')
        app.init()
        self.client = app.app.test_client()
        self.manager = {'X-Demo-Role': 'manager'}
        self.proposal = {'route': 'RECOMMEND_APPROVE', 'facts': ['Из письма'], 'rules': ['P-1'], 'missing': [], 'reason': 'Обоснование', 'manager_note': 'Проверить', 'client_draft': 'Спасибо за обращение.'}

    def tearDown(self):
        self.tmp.cleanup()

    def analyze(self, case_id):
        with patch.object(app, 'call_model', return_value=dict(self.proposal)):
            return self.client.post('/api/cases/' + case_id + '/analyze', headers=self.manager)

    def decide(self, case_id, route='RECOMMEND_APPROVE', headers=None):
        return self.client.post('/api/cases/' + case_id + '/decide', headers=headers or self.manager, json={'route': route, 'explanation': 'Проверено', 'client_draft': 'Решение проверено.'})

    def test_gate_and_client_isolation(self):
        self.assertEqual(len(self.client.get('/api/cases').json), 16)
        self.assertEqual(self.decide('RC-6001').status_code, 409)
        self.assertEqual(self.analyze('RC-6001').status_code, 200)
        client = self.client.get('/api/cases/RC-6001').json
        self.assertNotIn('proposal', client)
        self.assertNotIn('history', client)
        self.assertEqual(self.client.post('/api/cases/RC-6001/decide', json={}).status_code, 403)
        self.assertEqual(self.decide('RC-6001').json['authorization'], 'RA-DEMO-RC-6001')
        self.assertEqual(self.decide('RC-6001').status_code, 409)

    def test_duplicate_and_high_value_override(self):
        self.analyze('RC-6005')
        self.assertEqual(self.client.get('/api/cases/RC-6005', headers=self.manager).json['proposal']['route'], 'DUPLICATE_OR_PROCESSED')
        self.assertEqual(self.decide('RC-6005').status_code, 409)
        self.assertIsNone(self.decide('RC-6005', 'DUPLICATE_OR_PROCESSED').json['authorization'])
        self.analyze('RC-6004')
        self.assertEqual(self.client.get('/api/cases/RC-6004', headers=self.manager).json['proposal']['route'], 'MANUAL_REVIEW')

    def test_bad_model_and_missing_key(self):
        with patch.object(app, 'call_model', return_value={**self.proposal, 'rules': ['C-999']}):
            self.assertEqual(self.client.post('/api/cases/RC-6001/analyze', headers=self.manager).status_code, 422)
        with patch.dict(os.environ, {'YANDEX_API_KEY': ''}):
            self.assertEqual(self.client.post('/api/cases/RC-6001/analyze', headers=self.manager).status_code, 422)
        self.assertEqual(self.client.get('/api/cases/RC-6001').json['state'], 'OPEN')

    def test_yandex_request_and_structured_response(self):
        result = dict(self.proposal)
        payload = json.dumps({'choices': [{'message': {'content': json.dumps(result)}}]}).encode()
        with patch.dict(os.environ, {'YANDEX_API_KEY': 'test-key', 'YANDEX_FOLDER_ID': 'folder', 'YANDEX_MODEL_URI': 'gpt://folder/yandexgpt-5.1', 'YANDEX_BASE_URL': 'https://ai.api.cloud.yandex.net/v1', 'YANDEX_TEMPERATURE': '0.3', 'YANDEX_MAX_TOKENS': '3000'}), patch('urllib.request.urlopen', return_value=io.BytesIO(payload)) as send:
            self.assertEqual(app.call_model({'opened_at': '2026-09-10T13:21:00+03:00'}, {'delivered_at': '2026-09-04'}, [], '', ''), result)
        req = send.call_args.args[0]
        body = json.loads(req.data)
        self.assertEqual(req.full_url, 'https://ai.api.cloud.yandex.net/v1/chat/completions')
        self.assertEqual(req.get_header('Authorization'), 'Api-Key test-key')
        self.assertEqual(req.get_header('Openai-project'), 'folder')
        self.assertEqual(body['response_format']['type'], 'json_schema')
        self.assertEqual(body['max_tokens'], 3000)
        sent = json.loads(body['messages'][1]['content'])
        self.assertEqual(sent['delivery_elapsed'], {'days_after_delivery': 6, 'within_14_days': True})

    def test_delivery_elapsed_boundaries(self):
        order = {'delivered_at': '2026-09-01'}
        for day, expected in [('2026-09-01', (0, True)), ('2026-09-15', (14, True)), ('2026-09-16', (15, False))]:
            result = app.delivery_elapsed({'opened_at': day + 'T10:00:00+03:00'}, order)
            self.assertEqual((result['days_after_delivery'], result['within_14_days']), expected)
        self.assertIsNone(app.delivery_elapsed({'opened_at': '2026-08-31T10:00:00+03:00'}, order))


if __name__ == '__main__':
    unittest.main()
