
import os 
import socket 
import json
import time
import urllib.request
import urllib.error

LANG = "python"
GATEWAY_URL = os.getenv("GATEWAY_URL", "http://localhost:3000")
METRICS_PORT = int(os.getenv("METRICS_PORT", "9100"))
POLL_MS = int(os.getenv("POLL_MS", "1000"))
INTERACTIONS = os.getenv("INTERACTIONS", "0").lower() in ("1", "true", "oui")
WORKER_NAME = os.getenv("WORKER_NAME", socket.gethostname())
STEP_DELAY_MS = int(os.getenv("STEP_DELAY_MS", "40"))


def callGateway(method, path, body=None):
    requete = urllib.request.Request(
        url=GATEWAY_URL + path,
        data=json.dumps(body).encode() if body is not None else None,
        headers={"Content-Type": "application/json"} if body is not None else {},
        method=method
    )

    try:
        with urllib.request.urlopen(requete) as reponse:
            code = reponse.status
            donnees = json.loads(reponse.read()) if code == 200 else None
            return {"status": code, "body": donnees}

    except urllib.error.HTTPError as erreur:
        return {"status": erreur.code, "body": None}

def demandeGalaxie():
    print(f"worker {WORKER_NAME} ({LANG}) prêt")
    while True:
        claim = callGateway("POST", "/api/galaxies/claim", {
            "worker": WORKER_NAME,
            "lang": LANG
        })

        if claim["status"] == 204:
            time.sleep(POLL_MS / 1000)
            continue
        if claim["status"] != 200:
            raise RuntimeError(f"Erreur d'adoption HTTP {claim['status']}")

        galaxy = claim["body"]["galaxy"]
        state = claim["body"]["state"]
        print(f"Galaxie {galaxy['id']} adoptée au pas {state['step']} / {galaxy['steps']}")
        return galaxy, state


