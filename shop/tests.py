import uuid

from django.test import TestCase

# Create your tests here.
def uuid12():
    d = uuid.uuid4()
    print(str(d)[:12])

file = 'test.txt'
needs = ['admin.py', 'apps.py', 'models.py', 'serializers.py', 'signals.py', 'urls.py', 'views.py', 'telegram_bot.py', '../rello/settings.py', '../rello/urls.py']
for m in needs:
    with open(file, "a", encoding="utf-8") as f:
        with open(m, 'r', encoding="utf-8", errors="ignore") as ms:
            des = ms.read()
            f.write("rello is project, shop is app")
            f.write(f"#\n\n\n--------------------------   {m.upper()}  --------------------------------------------------\n\n\n")
            f.writelines(des)
