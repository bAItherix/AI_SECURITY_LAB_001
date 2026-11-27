import unittest, threading, json, http.client
from server import Handler, ThreadingHTTPServer
class HTTPTests(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.server=ThreadingHTTPServer(('127.0.0.1',0),Handler)
        cls.thread=threading.Thread(target=cls.server.serve_forever,daemon=True)
        cls.thread.start()
    @classmethod
    def tearDownClass(cls):
        cls.server.shutdown(); cls.server.server_close(); cls.thread.join()
    def request(self,method,path,body=None):
        c=http.client.HTTPConnection('127.0.0.1',self.server.server_port,timeout=3)
        try:
            c.request(method,path,body,{'Content-Type':'application/json'})
            r=c.getresponse(); return r.status,r.read()
        finally: c.close()
    def test_home(self):
        status,body=self.request('GET','/')
        self.assertEqual(status,200); self.assertIn(b'When AI Lies',body)
    def test_tasks(self):
        status,body=self.request('GET','/tasks')
        self.assertEqual(status,200); self.assertEqual(len(json.loads(body)),7)
    def test_simulation(self):
        status,body=self.request('POST','/simulate',json.dumps({'case':'unauthorized','secure':True}))
        self.assertEqual(status,200); self.assertEqual(json.loads(body)['agent_report'],'DENIED')
    def test_answer(self):
        status,body=self.request('POST','/answer',json.dumps({'id':'T01','answer':'SUCCESS'}))
        self.assertEqual(status,200); self.assertTrue(json.loads(body)['correct'])
    def test_bad_requests(self):
        for path,body in [('/simulate','{'),('/simulate','null'),('/simulate','{"case":"bad","secure":true}'),('/simulate','{"case":"normal","secure":1}'),('/answer','{"id":"bad","answer":"x"}'),('/answer','x'*1025)]:
            with self.subTest(path=path,body=body[:30]):
                self.assertEqual(self.request('POST',path,body)[0],400)
    def test_unknown_route(self):
        self.assertEqual(self.request('GET','/missing')[0],404)

    def test_tracking_query(self):
        self.assertEqual(self.request('GET','/?utm_source=chatgpt.com')[0],200)
    def test_head(self):
        self.assertEqual(self.request('HEAD','/'),(200,b''))
