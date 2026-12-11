"""Vercel serverless entry point for the AirSense API."""
from app import Handler


class handler(Handler):
    """Reuse the tested AirSense request logic in a Vercel Function."""
    pass
