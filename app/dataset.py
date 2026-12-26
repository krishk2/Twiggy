import hashlib
import json
from pathlib import Path
from zipfile import ZipFile

SHA256 = "c05d33d4d9099778d618b759b38c6c995690047e83b50cb12ba56ad35ce5c68f"
ARCHIVE = Path("1797832421911-twiggy_genie_v1.zip")


def read_seed(path: Path = ARCHIVE):
    if hashlib.sha256(path.read_bytes()).hexdigest() != SHA256:
        raise ValueError("Expected the original Twiggy Genie v1 ZIP")

    with ZipFile(path) as archive:
        def load(name):
            return json.loads(archive.read(f"twiggy_genie_v1/{name}.json"))

        restaurants = load("restaurants")
        for restaurant in restaurants:
            restaurant.pop("description", None)
        return restaurants, load("dishes"), load("intents")
