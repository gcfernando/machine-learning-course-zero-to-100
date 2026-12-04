"""Check the same FastAPI application the browser calls, using its saved model."""
from fastapi.testclient import TestClient

from browser_app import app
from service import SCHEMA


def check():
    with TestClient(app) as client:
        home = client.get("/")
        assert home.status_code == 200 and 'id="contacts"' in home.text

        def submit(count, channel):
            return client.post("/predict", json=dict(schema=SCHEMA, prior_contacts=count, channel=channel))

        blank = submit(None, "phone").json()
        assert blank == submit(3, "phone").json()
        assert abs(blank["probability_subscribed"] - 0.29489906679966865) < 1e-12
        assert blank["contact"] and not blank["unknown_channel"]
        assert submit(0, "phone").json()["probability_subscribed"] != blank["probability_subscribed"]
        assert abs(submit(1, "email").json()["probability_subscribed"] - 0.3300667101918393) < 1e-12
        assert submit(3, "post").json()["unknown_channel"]
        for count in [-3, True, 1.5, 1000001]:
            assert submit(count, "phone").status_code == 400
        assert submit(0, "").status_code == 400
        assert submit(1000000, "phone").status_code == 200
        for fields in [dict(schema=SCHEMA, channel="phone"),
                       dict(schema="new", channel="phone", prior_contacts=1),
                       dict(schema=SCHEMA, channel="phone", prior_contacts=1, subscribed_within_7d=1)]:
            assert client.post("/predict", json=fields).status_code == 400
        assert client.post("/predict", content="{", headers={"Content-Type": "application/json"}).status_code == 422
    print("PASS home, accepted inputs, training-median parity, unknown channel and validation errors")


if __name__ == "__main__":
    check()

