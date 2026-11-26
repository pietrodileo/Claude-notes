# Cumulative production-hardening task: write the corrected version

*Module 4 · Screen 20 of 23 · S18*

Cumulative Module-Wide · 8 min

Write the corrected version of the application. For each defect you identified, show the fixed code and name what it changes.

### Application from the previous screen (for reference)

```
def answer(question, page_url):
    page = fetch(page_url)                       # untrusted content

    notes = read_file("/workspace/input/notes")
    write_file(page.suggested_path, summarize(page))

    resp = None
for i in range(5):
        try:
            resp = client.messages.create(model=MODEL, max_tokens=MAX_TOKENS, messages=msg(question))
            break
except Exception:
            time.sleep(0)

    return resp.content[0].text
```

[Free-response field: Write the corrected version of answer(), and name what each fix changes…]
---

[← Previous](../07-cumulative-task/s17-cumulative-production-hardening-task-find-the-three-defects-and-explain-each.md) · [Module index](../README.md) · [Next →](../08-key-takeaways/s19-key-takeaways.md)
