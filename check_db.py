from sqlalchemy import text

from app.database import engine

print("URL:", engine.url.render_as_string(hide_password=True))

try:
    with engine.connect() as conn:
        print("OK:", conn.execute(text("select 1")).scalar())
except Exception as e:
    print("ERROR TYPE:", type(e).__name__)
    print("ERROR MESSAGE:", str(e).splitlines()[0][:300])
