const SHEET_NAME = 'contacts';

function doPost(e) {
  try {
    const data = JSON.parse(e.postData.contents);
    const sheet = getOrCreateSheet_();

    const row = [
      data.created_at || new Date(),
      data.name || '',
      data.company_ja || '',
      data.title_ja || '',
      data.phone || '',
      data.email || '',
      data.website || '',
      data.address || '',
      '', // company_ko: formula
      '', // title_ko: formula
      data.raw_text || ''
    ];

    sheet.appendRow(row);

    const lastRow = sheet.getLastRow();

    // I열: 회사명 한국어, J열: 직책 한국어
    sheet.getRange(lastRow, 9).setFormula(`=IF(C${lastRow}="","",GOOGLETRANSLATE(C${lastRow},"ja","ko"))`);
    sheet.getRange(lastRow, 10).setFormula(`=IF(D${lastRow}="","",GOOGLETRANSLATE(D${lastRow},"ja","ko"))`);

    return ContentService
      .createTextOutput(JSON.stringify({ ok: true, row: lastRow }))
      .setMimeType(ContentService.MimeType.JSON);

  } catch (error) {
    return ContentService
      .createTextOutput(JSON.stringify({ ok: false, error: String(error) }))
      .setMimeType(ContentService.MimeType.JSON);
  }
}

function getOrCreateSheet_() {
  const ss = SpreadsheetApp.getActiveSpreadsheet();
  let sheet = ss.getSheetByName(SHEET_NAME);

  if (!sheet) {
    sheet = ss.insertSheet(SHEET_NAME);
  }

  if (sheet.getLastRow() === 0) {
    sheet.appendRow([
      '등록일',
      '이름',
      '회사_일본어',
      '직책_일본어',
      '전화번호',
      '이메일',
      '웹사이트',
      '주소',
      '회사_한국어',
      '직책_한국어',
      'OCR_원문'
    ]);
  }

  return sheet;
}
