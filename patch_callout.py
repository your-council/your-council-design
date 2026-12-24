import io, sys
path = 'DESIGN.md'
s = io.open(path, encoding='utf-8').read()
pairs = [
    ('Same structure, three copy variants across the concepts: "Not sure where to start?", "Can\'t find what you need?", "Need help?". Bottom of the page body, above the feedback band.',
     'Same structure, three statement copy variants: "If you need help to access a service", "If you need help to find a service", "If you cannot find what you need". The title is a statement, never a question (\u00a710). Bottom of the page body, above the feedback band.'),
    ('- The page feedback band is a labelled `<section>` with its own `h2`, outside `<main>`, so it reads after the page content and before the footer links.',
     '- The page feedback band is a labelled `<section>` with its own `h2`, outside `<main>`, so it reads after the page content and before the footer links.\n- **Questions only when an input follows.** Write headings, section names and callout titles as statements. Use a question only when it sits directly above a form control, such as "Is this page useful?" with Yes and No buttons. GOV.UK content design guidance says headings should not be questions: they are hard to frontload, and users want answers. Example: the callout title is "If you need help to access a service", not "Not sure where to start?".'),
]
for old, new in pairs:
    if old not in s:
        sys.exit('missing: ' + old[:60])
    s = s.replace(old, new, 1)
io.open(path, 'w', encoding='utf-8', newline='').write(s)
print('patched ok')
