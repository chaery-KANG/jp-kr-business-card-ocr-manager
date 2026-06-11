import os
import tempfile
from datetime import datetime

import streamlit as st
from PIL import Image

from utils.ocr import run_ocr
from utils.parser import parse_business_card
from utils.sheets import save_to_google_sheets


st.set_page_config(
    page_title="JP-KR Business Card OCR Manager",
    page_icon="📇",
    layout="wide"
)

st.title("📇 JP-KR Business Card OCR Manager")
st.caption("일본어 명함 OCR → 연락처 자동 추출 → Google Sheets 저장")

with st.sidebar:
    st.header("설정")
    st.write("Google Apps Script Web App URL을 입력하면 OCR 결과를 Google Sheets에 저장할 수 있습니다.")
    web_app_url = st.text_input(
        "Apps Script Web App URL",
        value=os.getenv("GOOGLE_APPS_SCRIPT_WEB_APP_URL", ""),
        type="password"
    )
    st.info("URL을 입력하지 않아도 OCR과 정보 추출은 실행됩니다.")

uploaded_file = st.file_uploader(
    "명함 이미지를 업로드하세요",
    type=["jpg", "jpeg", "png"]
)

if uploaded_file:
    image = Image.open(uploaded_file).convert("RGB")

    col1, col2 = st.columns([1, 1])

    with col1:
        st.subheader("업로드 이미지")
        st.image(image, use_container_width=True)

    with tempfile.NamedTemporaryFile(delete=False, suffix=".png") as tmp:
        image.save(tmp.name)
        temp_path = tmp.name

    if st.button("OCR 실행", type="primary"):
        with st.spinner("OCR 처리 중입니다. 첫 실행은 모델 다운로드 때문에 시간이 걸릴 수 있습니다."):
            ocr_lines = run_ocr(temp_path)
            parsed = parse_business_card(ocr_lines)

        st.session_state["ocr_lines"] = ocr_lines
        st.session_state["parsed"] = parsed

    if "ocr_lines" in st.session_state:
        with col2:
            st.subheader("OCR 원문")
            st.text_area(
                "추출된 텍스트",
                value="\n".join(st.session_state["ocr_lines"]),
                height=260
            )

        st.subheader("자동 추출 결과")

        parsed = st.session_state["parsed"]

        edit_col1, edit_col2, edit_col3 = st.columns(3)
        with edit_col1:
            name = st.text_input("이름(일본어 원문)", parsed.get("name", ""))
            company_ja = st.text_input("회사/기관명(일본어)", parsed.get("company_ja", ""))
            title_ja = st.text_input("직책(일본어)", parsed.get("title_ja", ""))

        with edit_col2:
            phone = st.text_input("전화번호", parsed.get("phone", ""))
            email = st.text_input("이메일", parsed.get("email", ""))
            website = st.text_input("웹사이트", parsed.get("website", ""))

        with edit_col3:
            address = st.text_area("주소/기타", parsed.get("address", ""), height=130)

        raw_text = "\n".join(st.session_state["ocr_lines"])

        payload = {
            "created_at": datetime.now().strftime("%Y-%m-%d %H:%M:%S"),
            "name": name,
            "company_ja": company_ja,
            "title_ja": title_ja,
            "phone": phone,
            "email": email,
            "website": website,
            "address": address,
            "raw_text": raw_text
        }

        st.markdown("### Google Sheets 저장")
        st.caption("시트의 한국어 컬럼은 Apps Script가 GOOGLETRANSLATE 수식을 자동으로 넣습니다.")

        if st.button("Google Sheets에 저장"):
            if not web_app_url:
                st.error("왼쪽 사이드바에 Apps Script Web App URL을 입력해주세요.")
            else:
                ok, message = save_to_google_sheets(web_app_url, payload)
                if ok:
                    st.success(message)
                else:
                    st.error(message)

        with st.expander("전송 데이터 확인"):
            st.json(payload)
else:
    st.info("명함 이미지를 업로드하면 OCR을 시작할 수 있습니다.")
