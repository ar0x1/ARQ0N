"""Tests for speech configuration."""

from arq0n.core.config import SpeechConfig, ARQ0NConfig


def test_speech_config_defaults():
    cfg = SpeechConfig()
    assert cfg.backend == "auto"
    assert cfg.model == "base"
    assert cfg.language == ""
    assert cfg.device == "auto"
    assert cfg.compute_type == "float16"


def test_arq0n_config_has_speech():
    cfg = ARQ0NConfig()
    assert hasattr(cfg, "speech")
    assert isinstance(cfg.speech, SpeechConfig)
    assert cfg.speech.backend == "auto"


def test_arq0n_system_has_speech_backend():
    """ARQ0NSystem has a speech_backend attribute."""
    from arq0n.system import ARQ0NSystem

    assert "speech_backend" in ARQ0NSystem.__dataclass_fields__
