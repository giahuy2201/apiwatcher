from typing import Dict
from api.models import APIConfig

tracked_apis: Dict[str, APIConfig] = {}
last_hash: Dict[str, str] = {}
next_due: Dict[str, float] = {}
