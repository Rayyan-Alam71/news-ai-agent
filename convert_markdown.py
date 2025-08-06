from mail_sent import send_mail
import markdown
with open("example.md", "r", encoding="utf-8") as f:
    md_text = f.read()

html = markdown.markdown(md_text)
print(html)
send_mail(html)
# Save to HTML file
with open("output.html", "w", encoding="utf-8") as f:
    f.write(html)

