import os


def _int_env(name: str, default: int, *, minimum: int = 1,
             maximum: int | None = None) -> int:
    """Read and validate an integer environment setting.

    Raise a clear error at startup instead of failing later in audio or SMTP
    code with an opaque ValueError or invalid runtime configuration.
    """
    raw_value = os.getenv(name)
    if raw_value is None or not raw_value.strip():
        return default

    try:
        value = int(raw_value)
    except ValueError as exc:
        raise ValueError(
            f"{name} must be an integer; received {raw_value!r}"
        ) from exc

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
    "LLM_PROVIDER": os.getenv("LLM_PROVIDER", "gemini"),
    "LLM_MODEL": os.getenv("LLM_MODEL", "gemini-1.5-flash"),

    # Alias used by some Sarvam SDK integrations.
    "API_KEY": os.getenv("SARVAM_API_KEY", ""),
    "STT_LANGUAGE": os.getenv("STT_LANGUAGE", "hi-IN"),
    "STT_MODEL": os.getenv("STT_MODEL", "saaras:v3"),
    "STT_MODE": os.getenv("STT_MODE", "transcribe"),

    "TTS_LANGUAGE": os.getenv("TTS_LANGUAGE", "hi-IN"),
    "TTS_SPEAKER": os.getenv("TTS_SPEAKER", "anushka"),
    "TTS_MODEL": os.getenv("TTS_MODEL", "bulbul:v2"),

    "RECORD_SECONDS": _int_env("RECORD_SECONDS", 6),
    "SAMPLE_RATE": _int_env("SAMPLE_RATE", 16000),
    "AUDIO_FILE": os.getenv("AUDIO_FILE", "temp_input.wav"),
    "OUTPUT_AUDIO": os.getenv("OUTPUT_AUDIO", "temp_output.wav"),
    "REQUIRE_WAKE_WORD": os.getenv("REQUIRE_WAKE_WORD", "false").lower() == "true",
    "EMAIL_ADDRESS": os.getenv("EMAIL_ADDRESS", ""),
    "EMAIL_PASSWORD": os.getenv("EMAIL_PASSWORD", ""),
    "SMTP_SERVER": os.getenv("SMTP_SERVER", "smtp.gmail.com"),
    "SMTP_PORT": _int_env("SMTP_PORT", 587, maximum=65535),
    "DEFAULT_BROWSER": os.getenv("DEFAULT_BROWSER", "chrome"),
    "JARVIS_NAME": os.getenv("JARVIS_NAME", "Jarvis"),
    "USER_NAME": os.getenv("USER_NAME", "Boss"),
}
