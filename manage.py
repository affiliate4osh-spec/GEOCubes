"""Operator tasks.
  python manage.py set-plan you@example.com pro
  python manage.py recheck        # run weekly from cron: live audit for paying users
"""
import sys
from fastapi import HTTPException
from app import db, main

if sys.argv[1:2] == ["set-plan"] and len(sys.argv) == 4 and sys.argv[3] in main.PLANS:
    with db.connect() as c:
        n = c.execute("UPDATE users SET plan=? WHERE email=?", (sys.argv[3], sys.argv[2].lower())).rowcount
    print("updated" if n else "no such user")
elif sys.argv[1:] == ["recheck"]:
    with db.connect() as c:
        rows = c.execute("SELECT b.id bid, u.* FROM businesses b JOIN users u ON u.id=b.user_id WHERE u.plan!='free'").fetchall()
    for r in rows:
        try:
            main.run_audit(dict(r), r["bid"], "live"); print("checked", r["bid"])
        except HTTPException as ex:
            print("skipped", r["bid"], ex.detail)
else:
    print(__doc__)
