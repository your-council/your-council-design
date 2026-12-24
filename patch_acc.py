import io, sys
path = 'DESIGN.md'
s = io.open(path, encoding='utf-8').read()
old = 'Panels are authored open and readable without JS; `js/components.js` applies the collapsed state. Used on `report-a-pothole.html` ("Common questions").'
new = 'Panels are authored open and readable without JS; `js/components.js` applies the collapsed state. Trigger titles are statements, never questions ("How long a repair takes", "Reporting a pothole on a pavement"), because no input follows them (\u00a710). Used on `report-a-pothole.html` ("Common questions").'
if old not in s:
    sys.exit('missing')
io.open(path, 'w', encoding='utf-8', newline='').write(s.replace(old, new, 1))
print('patched ok')
