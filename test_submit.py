import urllib.request
import urllib.parse

try:
    # 1. Login to get session cookie
    cj = urllib.request.HTTPCookieProcessor()
    opener = urllib.request.build_opener(cj)
    
    login_data = urllib.parse.urlencode({'email': 'admin@stayease.com', 'password': 'admin123'}).encode('utf-8')
    req1 = urllib.request.Request('http://127.0.0.1:5000/login', data=login_data)
    res1 = opener.open(req1)
    print("Login status:", res1.status)
    
    # 2. Book
    book_data = urllib.parse.urlencode({
        'check_in': '2026-06-01',
        'check_out': '2026-06-05',
        'guests': '2',
        'phone': '1234567890'
    }).encode('utf-8')
    
    req2 = urllib.request.Request('http://127.0.0.1:5000/book/1', data=book_data)
    res2 = opener.open(req2)
    print("Book status:", res2.status, res2.url)
except Exception as e:
    print("Error:", e)
    if hasattr(e, 'read'):
        print(e.read().decode())
