from datetime import datetime, timezone

import httpx

from app.models import CheckResult


def check_website(url: str) -> CheckResult:
    checked_at = datetime.now(timezone.utc)

    try:
        response = httpx.get(url, timeout=5, follow_redirects= True)
        return CheckResult(
            name = url,
            target_type = "website",
            is_up = response.status_code < 400,
            last_checked = checked_at,
            latencey_ms = response.elapsed.total_seconds() * 1000,    
        )
    except httpx.RequestError as error:
        print(f"Check failed for {url}: {error}")
        return CheckResult(
            name = url,
            target_type = "website",
            is_up = False,
            latencey_ms = checked_at,    
        )
       


if __name__ == "__main__":
    print(check_website("https://github.com"))
    print(check_website("https://not-a-real-site.invalid"))