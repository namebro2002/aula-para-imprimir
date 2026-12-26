"""Lee de Search Console cuántos clics trajo cada página en 28 días. Sin credenciales, devuelve {}."""
import os, json, datetime as d
from urllib.parse import quote


def visitas():
    cred, sitio = os.getenv("GSC_CREDENCIALES"), os.getenv("GSC_SITIO")
    if not (cred and sitio): return {}
    from google.oauth2 import service_account
    from google.auth.transport.requests import AuthorizedSession
    c = service_account.Credentials.from_service_account_info(json.loads(cred), scopes=["https://www.googleapis.com/auth/webmasters.readonly"])
    hoy = d.date.today()
    r = AuthorizedSession(c).post(f"https://searchconsole.googleapis.com/webmasters/v3/sites/{quote(sitio, safe='')}/searchAnalytics/query",
        json={"startDate": str(hoy - d.timedelta(28)), "endDate": str(hoy), "dimensions": ["page"], "rowLimit": 5000}, timeout=60)
    r.raise_for_status()
    return {f["keys"][0].rstrip("/").split("/")[-1]: f["clicks"] for f in r.json().get("rows", [])}
