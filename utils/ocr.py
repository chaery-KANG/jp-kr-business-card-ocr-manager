from functools import lru_cache
from typing import List

import easyocr


@lru_cache(maxsize=1)
def get_reader():
    """
    EasyOCR Reader는 최초 로딩이 오래 걸리므로 캐싱합니다.
    일본어 명함에는 일본어와 영어가 섞여 있는 경우가 많아 ja, en을 사용합니다.
    """
    return easyocr.Reader(["ja", "en"], gpu=False)


def run_ocr(image_path: str) -> List[str]:
    """
    이미지에서 텍스트를 추출하고 confidence가 너무 낮은 결과는 제외합니다.
    """
    reader = get_reader()
    results = reader.readtext(image_path, detail=1, paragraph=False)

    lines = []
    for _, text, confidence in results:
        cleaned = text.strip()
        if cleaned and confidence >= 0.25:
            lines.append(cleaned)

    return lines
