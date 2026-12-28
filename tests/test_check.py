
import json

import check

# Test 1: HTTP error should return DOWN

def test_website_http_error(monkeypatch):

    class FakeResponse:
        status_code = 404

    def fake_get(*args, **kwargs):
        return FakeResponse()

    monkeypatch.setattr(check.requests, "get", fake_get)

    result = check.check_site("https://example.com")

    assert result["status"] == "DOWN"
    assert result["status_code"] == 404


# Test 2: Connection error should return DOWN

def test_website_connection_error(monkeypatch):

    def fake_get(*args, **kwargs):
        raise check.requests.exceptions.ConnectionError(
            "Connection failed"
        )

    monkeypatch.setattr(check.requests, "get", fake_get)

    result = check.check_site("https://invalid.example")

    assert result["status"] == "DOWN"
    assert result["status_code"] is None


# Test 3: Read sites and skip blank lines

def test_read_sites(tmp_path, monkeypatch):

    sites_file = tmp_path / "sites.txt"

    sites_file.write_text(
        "https://google.com\n\nhttps://github.com\n\n"
    )

    monkeypatch.setattr(check, "SITES_FILE", sites_file)

    result = check.read_sites()

    assert result == [
        "https://google.com",
        "https://github.com"
    ]


# Test 4: Append monitoring history

def test_save_history(tmp_path, monkeypatch):

    results_file = tmp_path / "results" / "history.json"

    monkeypatch.setattr(check, "RESULTS_FILE", results_file)

    first_result = {
        "site": "https://google.com",
        "status": "UP"
    }

    second_result = {
        "site": "https://github.com",
        "status": "UP"
    }

    check.save_history([first_result])
    check.save_history([second_result])

    with open(results_file, "r") as file:
        history = json.load(file)

    assert len(history) == 2
    assert history[0]["site"] == "https://google.com"
    assert history[1]["site"] == "https://github.com"
