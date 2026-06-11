from typing import Dict, Tuple

import requests


def save_to_google_sheets(web_app_url: str, payload: Dict[str, str]) -> Tuple[bool, str]:
    """
    Apps Script Web App URL로 JSON을 POST합니다.
    """
    try:
        response = requests.post(web_app_url, json=payload, timeout=15)
        if response.ok:
            return True, "Google Sheets에 저장했습니다."
        return False, f"저장 실패: HTTP {response.status_code} / {response.text}"
    except Exception as e:
        return False, f"저장 중 오류가 발생했습니다: {e}"
