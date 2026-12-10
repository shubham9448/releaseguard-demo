# ReleaseGuard demonstration only
# Related GitHub issue: #2

import time


def validate_token(token_data):

    if not token_data:
        return False

    expiry_time = token_data.get("exp")

    if expiry_time is None:
        return False

    if expiry_time <= time.time():
        return False

    return True
