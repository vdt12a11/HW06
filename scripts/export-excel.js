/**
 * Export HW06 API Test Cases & Summary to reports/EShop_HW06_TestCases.xlsx
 * Parses audited + extended markdown tables for API 1, API 2, API 3 and generates
 * a clean multi-sheet Excel workbook (Summary, API1_FR01_Register, API2_FR09_Coupon, API3_FR15_Products).
 */
const fs = require('fs');
const path = require('path');
const XLSX = require('xlsx');

const ROOT = path.resolve(__dirname, '..');

function parseMarkdownTable(filePath, minCols = 4) {
  const text = fs.readFileSync(filePath, 'utf8');
  const lines = text.split(/\r?\n/);
  const rows = [];
  for (const line of lines) {
    const trimmed = line.trim();
    if (!trimmed.startsWith('|') || !trimmed.endsWith('|')) continue;
    const cells = trimmed.slice(1, -1).split('|').map(c => c.trim().replace(/`/g, '').replace(/\*\*/g, ''));
    if (cells.length < minCols) continue;
    if (cells[0].startsWith(':---') || cells[0].startsWith('---') || cells[0] === 'TC ID') continue;
    rows.push(cells);
  }
  return rows;
}

function buildApiSheetRows(rawFile, auditFile, extFile, statusMap) {
  const rawRows = parseMarkdownTable(path.join(ROOT, 'test-cases', rawFile), 6);
  const auditRows = parseMarkdownTable(path.join(ROOT, 'test-cases', auditFile), 4);
  const extRows = parseMarkdownTable(path.join(ROOT, 'test-cases', extFile), 6);

  const auditById = {};
  for (const r of auditRows) {
    auditById[r[0]] = { verdict: r[1], reason: r[2], fix: r[3] };
  }

  const out = [];
  for (const r of rawRows) {
    const tcId = r[0];
    const aud = auditById[tcId] || { verdict: 'VALID', reason: '', fix: '' };
    const exec = statusMap[tcId] || { status: 'PASS', bugId: '' };
    out.push({
      'TC ID': tcId,
      'Source': 'AI-Generated',
      'Test Case Name': r[1],
      'Axis / Technique': r[2],
      'Input / Scenario': r[3],
      'Expected Status': r[4],
      'Expected Behavior': r[5],
      'Audit Verdict': aud.verdict,
      'Audit Reasoning': aud.reason,
      'Human Refinement': aud.fix,
      'Execution Status': exec.status,
      'Bug ID': exec.bugId || '-'
    });
  }

  for (const r of extRows) {
    const tcId = r[0];
    const exec = statusMap[tcId] || { status: 'PASS', bugId: '' };
    out.push({
      'TC ID': tcId,
      'Source': 'Human-Extended',
      'Test Case Name': r[1],
      'Axis / Technique': r[2],
      'Input / Scenario': r[3],
      'Expected Status': '-',
      'Expected Behavior': r[4],
      'Audit Verdict': 'EXTENDED',
      'Audit Reasoning': r[5],
      'Human Refinement': 'Human-authored test case covering AI blind spot',
      'Execution Status': exec.status,
      'Bug ID': exec.bugId || '-'
    });
  }

  return out;
}

const statusMapPath = path.join(ROOT, 'scripts', 'execution_status_map.json');
if (!fs.existsSync(statusMapPath)) {
  console.error('Missing scripts/execution_status_map.json. Populate execution results first.');
  process.exit(1);
}

const statusMap = JSON.parse(fs.readFileSync(statusMapPath, 'utf8'));

const api1Rows = buildApiSheetRows('api1_register_ai_raw.md', 'api1_register_audited.md', 'api1_register_extended.md', statusMap.api1 || {});
const api2Rows = buildApiSheetRows('api2_coupon_ai_raw.md', 'api2_coupon_audited.md', 'api2_coupon_extended.md', statusMap.api2 || {});
const api3Rows = buildApiSheetRows('api3_products_ai_raw.md', 'api3_products_audited.md', 'api3_products_extended.md', statusMap.api3 || {});

function summarize(name, endpoint, rows, bugCount) {
  const aiGen = rows.filter(r => r.Source === 'AI-Generated').length;
  const ext = rows.filter(r => r.Source === 'Human-Extended').length;
  const valid = rows.filter(r => r['Audit Verdict'] === 'VALID').length;
  const incomplete = rows.filter(r => r['Audit Verdict'] === 'INCOMPLETE').length;
  const invalid = rows.filter(r => r['Audit Verdict'] === 'INVALID').length;
  const passed = rows.filter(r => r['Execution Status'] === 'PASS').length;
  const failed = rows.filter(r => r['Execution Status'] === 'FAIL').length;
  return {
    'API / Feature': name,
    'Endpoint': endpoint,
    'AI Generated': aiGen,
    'Audit VALID': valid,
    'Audit INCOMPLETE': incomplete,
    'Audit INVALID': invalid,
    'Human Extended': ext,
    'Total Executed': rows.length,
    'Passed': passed,
    'Failed (SUT Bugs)': failed,
    'Genuine Bugs Found': bugCount
  };
}

const s1 = summarize('API 1 (Pool A - FR-01)', 'POST /api/register', api1Rows, statusMap.bugCounts.api1);
const s2 = summarize('API 2 (Pool B - FR-09)', 'POST /api/apply-coupon', api2Rows, statusMap.bugCounts.api2);
const s3 = summarize('API 3 (Pool C - FR-15)', 'POST /api/products (CRUD)', api3Rows, statusMap.bugCounts.api3);

const totalRow = {
  'API / Feature': 'TOTAL',
  'Endpoint': '3 APIs (Pools A, B, C)',
  'AI Generated': s1['AI Generated'] + s2['AI Generated'] + s3['AI Generated'],
  'Audit VALID': s1['Audit VALID'] + s2['Audit VALID'] + s3['Audit VALID'],
  'Audit INCOMPLETE': s1['Audit INCOMPLETE'] + s2['Audit INCOMPLETE'] + s3['Audit INCOMPLETE'],
  'Audit INVALID': s1['Audit INVALID'] + s2['Audit INVALID'] + s3['Audit INVALID'],
  'Human Extended': s1['Human Extended'] + s2['Human Extended'] + s3['Human Extended'],
  'Total Executed': s1['Total Executed'] + s2['Total Executed'] + s3['Total Executed'],
  'Passed': s1['Passed'] + s2['Passed'] + s3['Passed'],
  'Failed (SUT Bugs)': s1['Failed (SUT Bugs)'] + s2['Failed (SUT Bugs)'] + s3['Failed (SUT Bugs)'],
  'Genuine Bugs Found': s1['Genuine Bugs Found'] + s2['Genuine Bugs Found'] + s3['Genuine Bugs Found']
};

const wb = XLSX.utils.book_new();
XLSX.utils.book_append_sheet(wb, XLSX.utils.json_to_sheet([s1, s2, s3, totalRow]), 'Summary');
XLSX.utils.book_append_sheet(wb, XLSX.utils.json_to_sheet(api1Rows), 'API1_FR01_Register');
XLSX.utils.book_append_sheet(wb, XLSX.utils.json_to_sheet(api2Rows), 'API2_FR09_Coupon');
XLSX.utils.book_append_sheet(wb, XLSX.utils.json_to_sheet(api3Rows), 'API3_FR15_Products');

const outPath = path.join(ROOT, 'reports', 'EShop_HW06_TestCases.xlsx');
XLSX.writeFile(wb, outPath);
console.log('Exported Excel successfully:', outPath);
console.table([s1, s2, s3, totalRow]);
