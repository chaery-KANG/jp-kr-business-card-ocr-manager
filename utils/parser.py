import re
from typing import Dict, List


TITLE_KEYWORDS = [
    "代表取締役", "取締役", "専務理事", "常務理事", "理事", "社長", "副社長",
    "部長", "課長", "係長", "主任", "担当", "記者", "編集委員", "教授", "准教授"
]

COMPANY_KEYWORDS = [
    "株式会社", "有限会社", "合同会社", "一般社団法人", "公益社団法人",
    "財団法人", "協会", "連合会", "新聞", "放送", "テレビ", "大学", "省", "庁", "市役所", "区役所"
]


def extract_email(text: str) -> str:
    pattern = r"[A-Za-z0-9._%+\-]+@[A-Za-z0-9.\-]+\.[A-Za-z]{2,}"
    match = re.search(pattern, text)
    return match.group(0) if match else ""


def extract_phone(text: str) -> str:
    patterns = [
        r"(?:\+81[-\s]?)?0\d{1,4}[-\s]?\d{1,4}[-\s]?\d{3,4}",
        r"\+81[-\s]?\d{1,4}[-\s]?\d{1,4}[-\s]?\d{3,4}"
    ]
    for pattern in patterns:
        match = re.search(pattern, text)
        if match:
            return match.group(0)
    return ""


def extract_website(text: str) -> str:
    pattern = r"(https?://[^\s]+|www\.[^\s]+)"
    match = re.search(pattern, text)
    return match.group(0) if match else ""


def find_line_by_keywords(lines: List[str], keywords: List[str]) -> str:
    for line in lines:
        if any(keyword in line for keyword in keywords):
            return line
    return ""


def guess_name(lines: List[str], company: str, title: str, email: str, phone: str, website: str) -> str:
    """
    일본어 이름은 자동 한글 변환이 부정확할 수 있으므로 원문을 추출 후보로만 둡니다.
    보통 명함에서 회사/직책/연락처가 아닌 2~6자 한자 라인이 이름일 가능성이 높습니다.
    """
    excluded = {company, title, email, phone, website}
    for line in lines:
        s = line.strip()
        if not s or s in excluded:
            continue
        if any(k in s for k in COMPANY_KEYWORDS + TITLE_KEYWORDS):
            continue
        if re.search(r"[@\d]|www|http|TEL|FAX|〒", s, re.IGNORECASE):
            continue
        # 한자/가나/영문 이름 후보
        if 2 <= len(s.replace(" ", "").replace("　", "")) <= 12:
            return s
    return ""


def parse_business_card(lines: List[str]) -> Dict[str, str]:
    text = "\n".join(lines)

    email = extract_email(text)
    phone = extract_phone(text)
    website = extract_website(text)
    company = find_line_by_keywords(lines, COMPANY_KEYWORDS)
    title = find_line_by_keywords(lines, TITLE_KEYWORDS)
    name = guess_name(lines, company, title, email, phone, website)

    address_candidates = [
        line for line in lines
        if ("〒" in line or "東京都" in line or "大阪" in line or "区" in line or "市" in line)
        and line not in [company, title, name]
    ]

    return {
        "name": name,
        "company_ja": company,
        "title_ja": title,
        "phone": phone,
        "email": email,
        "website": website,
        "address": "\n".join(address_candidates),
    }
