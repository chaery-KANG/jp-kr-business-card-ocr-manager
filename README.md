# JP-KR Business Card OCR Manager

일본어 명함을 OCR로 인식하여 연락처를 자동 정리하고 Google Sheets에 저장하는 프로젝트입니다.

일본 현지 취재 및 대외 협력 과정에서 수집되는 명함을 효율적으로 관리하기 위해 만들었습니다.

## Features

- 일본어 명함 OCR
- 이름, 회사명, 직책, 전화번호, 이메일, 웹사이트 자동 추출
- Google Apps Script Web App을 통한 Google Sheets 저장
- Google Sheets의 `GOOGLETRANSLATE` 함수로 회사명/직책 한국어 자동 변환
- OCR 원문 보관

## Tech Stack

- Python
- Streamlit
- EasyOCR
- Regex
- Google Apps Script
- Google Sheets

## Project Structure

```text
jp-kr-business-card-ocr-manager
├─ app.py
├─ requirements.txt
├─ README.md
├─ .gitignore
├─ utils
│  ├─ ocr.py
│  ├─ parser.py
│  └─ sheets.py
└─ appsscript
   └─ Code.gs
```

## How to Run

### 1. 가상환경 생성

```powershell
python -m venv venv
.\venv\Scripts\Activate.ps1
```

### 2. 라이브러리 설치

```powershell
pip install -r requirements.txt
```

### 3. 앱 실행

```powershell
streamlit run app.py
```

처음 OCR을 실행할 때 EasyOCR 모델을 다운로드하므로 시간이 걸릴 수 있습니다.

## Google Sheets 연동 방법

### 1. Google Sheets 생성

새 Google Sheets 파일을 만들고 이름을 예를 들어 `business_card_contacts`로 설정합니다.

### 2. Apps Script 열기

Google Sheets 상단 메뉴에서:

```text
확장 프로그램 → Apps Script
```

### 3. Code.gs 붙여넣기

`appsscript/Code.gs` 파일 내용을 Apps Script 편집기에 붙여넣습니다.

### 4. Web App 배포

Apps Script에서:

```text
배포 → 새 배포 → 유형 선택: 웹 앱
```

설정:

```text
실행 권한: 나
액세스 권한: 모든 사용자
```

배포 후 생성되는 Web App URL을 복사합니다.

### 5. Streamlit 앱에 URL 입력

앱 왼쪽 사이드바의 `Apps Script Web App URL` 칸에 붙여넣고 저장 버튼을 누르면 Google Sheets에 저장됩니다.

## Google Sheets 저장 컬럼

| 등록일 | 이름 | 회사_일본어 | 직책_일본어 | 전화번호 | 이메일 | 웹사이트 | 주소 | 회사_한국어 | 직책_한국어 | OCR_원문 |
|---|---|---|---|---|---|---|---|---|---|---|

한국어 컬럼은 Apps Script가 자동으로 아래 수식을 넣습니다.

```excel
=IF(C2="","",GOOGLETRANSLATE(C2,"ja","ko"))
=IF(D2="","",GOOGLETRANSLATE(D2,"ja","ko"))
```

## Notes

- 이름은 자동 한국어 변환하지 않습니다. 일본어 이름은 오역 가능성이 높아 원문 보관을 기본으로 합니다.
- 회사명과 직책은 Google Sheets의 번역 함수로 자동 변환합니다.
- OCR 결과는 이미지 품질, 글자 크기, 명함 레이아웃에 따라 달라질 수 있습니다.

## Git Commit Example

```powershell
git init
git add .
git commit -m "feat: initialize JP-KR business card OCR manager"
git branch -M main
git remote add origin https://github.com/chaery-KANG/jp-kr-business-card-ocr-manager.git
git push -u origin main
```
