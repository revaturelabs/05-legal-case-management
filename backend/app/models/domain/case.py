CASE_STATUSES = ["open", "active", "pending", "closed", "archived"]
CASE_TYPES = ["civil", "criminal", "corporate", "family", "property", "other"]

VALID_STATUS_TRANSITIONS = {
    "open": ["active", "pending", "closed"],
    "active": ["pending", "closed"],
    "pending": ["active", "closed"],
    "closed": ["archived"],
    "archived": [],
}
