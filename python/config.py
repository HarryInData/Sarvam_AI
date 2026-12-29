import os


def _env_bool(name: str, default: bool = False) -> bool:
    """Parse a boolean environment variable without silently accepting typos."""
    raw = os.getenv(name)
    if raw is None:
        return default

    value = raw.strip().lower()
    if value in {"1", "true", "yes", "on"}:
        return True
    if value in {"0", "false", "no", "off"}:
        return False
    raise ValueError(
        f"{name} must be a boolean value (true/false, 1/0, yes/no, on/off); "
        f"received {raw!r}"
    )


def _env_int(
    name: str,
    default: int,
    *,
    minimum: int = 1,
    maximum: int | None = None,
) -> int:
    """Parse and range-check an integer environment variable."""
    raw = os.getenv(name)
    try:
        value = default if raw is None else int(raw.strip())
    except ValueError as exc:
        raise ValueError(f"{name} must be an integer; received {raw!r}") from exc

    if value < minimum or (maximum is not None and value > maximum):
        bounds = f"at least {minimum}"
        if maximum is not None:
            bounds += f" and at most {maximum}"
        raise ValueError(f"{name} must be {bounds}; received {value}")
    return value


CONFIG = {
    "SARVAM_API_KEY": os.getenv("SARVAM_API_KEY", ""),
    "OPENAI_API_KEY": os.getenv("OPENAI_API_KEY", ""),
    "GEMINI_API_KEY": os.getenv("GEMINI_API_KEY", ""),
    "LLM_PROVIDER": os.getenv("LLM_PROVIDER", "gemini").strip().lower(),
    "LLM_MODEL": os.getenv("LLM_MODEL", "gemini-1.5-flash"),

    # Alias used by some Sarvam SDK integrations.
    "API_KEY": os.getenv("SARVAM_API_KEY", ""),
    "STT_LANGUAGE": os.getenv("STT_LANGUAGE", "hi-IN"),
    "STT_MODEL": os.getenv("STT_MODEL", "saaras:v3"),
    "STT_MODE": os.getenv("STT_MODE", "transcribe"),

    "TTS_LANGUAGE": os.getenv("TTS_LANGUAGE", "hi-IN"),
    "TTS_SPEAKER": os.getenv("TTS_SPEAKER", "anushka"),
    "TTS_MODEL": os.getenv("TTS_MODEL", "bulbul:v2"),

    "RECORD_SECONDS": _env_int("RECORD_SECONDS", 6),
    "SAMPLE_RATE": _env_int("SAMPLE_RATE", 16000),
    "AUDIO_FILE": os.getenv("AUDIO_FILE", "temp_input.wav"),
    "OUTPUT_AUDIO": os.getenv("OUTPUT_AUDIO", "temp_output.wav"),
    "REQUIRE_WAKE_WORD": _env_bool("REQUIRE_WAKE_WORD", False),
    "EMAIL_ADDRESS": os.getenv("EMAIL_ADDRESS", ""),
    "EMAIL_PASSWORD": os.getenv("EMAIL_PASSWORD", ""),
    "SMTP_SERVER": os.getenv("SMTP_SERVER", "smtp.gmail.com"),
    "SMTP_PORT": _env_int("SMTP_PORT", 587, maximum=65535),
    "DEFAULT_BROWSER": os.getenv("DEFAULT_BROWSER", "chrome"),
    "JARVIS_NAME": os.getenv("JARVIS_NAME", "Jarvis"),
    "USER_NAME": os.getenv("USER_NAME", "Boss"),
}
