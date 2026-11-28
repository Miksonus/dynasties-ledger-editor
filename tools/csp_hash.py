import base64, hashlib, re, sys
p = sys.argv[1]
html = open(p, encoding='utf-8', newline='').read()
a = html.index('<script>') + len('<script>'); b = html.rindex('</script>')
code = html[a:b].replace('\r\n', '\n').replace('\r', '\n')
h = base64.b64encode(hashlib.sha256(code.encode('utf-8')).digest()).decode()
html, n = re.subn(r"script-src 'sha256-[A-Za-z0-9+/=]*'", "script-src 'sha256-%s'" % h, html, count=1)
if not n: sys.exit('No CSP meta tag with script-src found')
open(p, 'w', encoding='utf-8', newline='').write(html)
print('sha256-' + h)
