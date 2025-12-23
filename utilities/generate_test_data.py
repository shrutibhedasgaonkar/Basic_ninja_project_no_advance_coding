from datetime import datetime


def generate_email_with_time_stamp():
    base_user = "user"
    domain = "@example.com"
    timestamp = datetime.now().strftime("%Y%m%d%H%M%S")
    print(f"{base_user}_{timestamp}{domain}")
    return f"{base_user}_{timestamp}{domain}"


