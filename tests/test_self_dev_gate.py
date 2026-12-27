from arq0n.server import arq0n_brain


def test_self_coding_is_off_unless_opted_in(monkeypatch):
    monkeypatch.delenv("ARQ0N_SELF_DEV", raising=False)
    said = arq0n_brain._run_tool_raw(
        "t", "self_dev", {"action": "start", "request": "x"}
    )
    assert "switched off" in said
