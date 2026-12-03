"""Integration tests using a simulated Ollama response, not real model inference."""
import unittest, threading, json, urllib.request, urllib.error, io
from unittest.mock import patch
import server
class Test(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.http=server.ThreadingHTTPServer(('127.0.0.1',0),server.Handler); server.PORT=cls.http.server_port
        cls.base=f'http://127.0.0.1:{server.PORT}'; threading.Thread(target=cls.http.serve_forever,daemon=True).start()
    @classmethod
    def tearDownClass(cls): cls.http.shutdown(); cls.http.server_close()
    def request(self,path,data=None,headers=None):
        if isinstance(data,dict): data=json.dumps(data).encode(); headers={'Content-Type':'application/json',**(headers or {})}
        req=urllib.request.Request(self.base+path,data=data,headers=headers or {})
        try: r=urllib.request.urlopen(req,timeout=5)
        except urllib.error.HTTPError as e: r=e
        with r: return r.status,r.read()
    def test_home(self):
        code,body=self.request('/'); self.assertEqual(code,200); self.assertIn(b'WhistleNote',body); self.assertIn(b'/api/translate',body)
    @patch('server.ollama')
    def test_status(self, mock):
        mock.return_value={'models':[{'name':server.MODEL}]}; code,body=self.request('/api/status'); self.assertTrue(json.loads(body)['ready'])
    @patch('server.ollama')
    def test_modes(self,mock):
        mock.return_value={'message':{'content':'simulated response'}}
        for mode in server.MODES:
            code,body=self.request('/api/analyze',{'text':'Test text','mode':mode}); self.assertEqual(code,200); self.assertEqual(json.loads(body)['result'],'simulated response')
        self.assertEqual(mock.call_count,4)
    @patch('server.ollama')
    def test_translation(self,mock):
        mock.return_value={'message':{'content':'नमस्ते'}}
        code,body=self.request('/api/translate',{'text':'Hello','source':'en','target':'hi'}); self.assertEqual(code,200); self.assertEqual(json.loads(body)['result'],'नमस्ते'); self.assertIn('Hindi',mock.call_args.args[1]['messages'][0]['content'])
        code,body=self.request('/api/translate',{'text':'Hello','source':'en','target':'en'}); self.assertEqual(json.loads(body)['result'],'Hello')
    @patch('server.ollama',side_effect=server.AppError('AI unavailable',503))
    def test_unavailable(self,mock):
        code,body=self.request('/api/analyze',{'text':'Test','mode':'Explain'}); self.assertEqual(code,503); self.assertIn('error',json.loads(body))
    def test_validation(self):
        for data in [{'text':'','mode':'Explain'},{'text':'Test','mode':'Other'},{'text':'x'*16001,'mode':'Explain'}]: self.assertIn(self.request('/api/analyze',data)[0],(400,413))
        self.assertEqual(self.request('/api/translate',{'text':'Hi','source':'en','target':'bad'})[0],400)
        self.assertEqual(self.request('/api/analyze',{'text':'Test','mode':'Explain'},{'Origin':'https://example.org'})[0],403)
    def test_txt(self):
        code,body=self.request('/api/extract',b'Hello',{'Content-Type':'application/octet-stream','X-File-Type':'txt'}); self.assertEqual(code,200); self.assertEqual(json.loads(body)['text'],'Hello')
    def test_docx(self):
        from docx import Document
        d=Document(); d.add_paragraph('Document test'); f=io.BytesIO(); d.save(f)
        code,body=self.request('/api/extract',f.getvalue(),{'Content-Type':'application/octet-stream','X-File-Type':'docx'}); self.assertEqual(code,200); self.assertIn('Document test',json.loads(body)['text'])
    def test_pdf(self):
        from pypdf import PdfWriter
        w=PdfWriter(); w.add_blank_page(width=100,height=100); f=io.BytesIO(); w.write(f)
        code,body=self.request('/api/extract',f.getvalue(),{'Content-Type':'application/octet-stream','X-File-Type':'pdf'}); self.assertEqual(code,400); self.assertIn('No readable text',json.loads(body)['error'])
if __name__=='__main__': unittest.main(verbosity=2)
