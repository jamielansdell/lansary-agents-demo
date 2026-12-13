/**
 * Lansary for Google Sheets. Extensions > Apps Script > paste this file > Save.
 * Then add your key: Extensions > Apps Script > Project Settings > Script properties > LANSARY_API_KEY = your key.
 * Get a key (100 free credits a month): https://lansary.com/agents/ or
 *   curl -X POST https://mcp.lansary.com/agent/v1/keys -H "Content-Type: application/json" -d '{"email":"you@company.com"}'
 *
 * Functions (results are cached for 6 hours so recalculation does not spend credits twice):
 *   =LANSARY_SEARCH("BAE Systems")            free: name, entity_ref, reference_token, company number
 *   =LANSARY_STATUS("01003142")               1 credit ($0.025): UK supplier status check by company number
 *   =LANSARY_SCREEN("01003142")               2 credits ($0.05): compliance and conduct screen
 *   =LANSARY_EVENTS("01003142,00065805")      1 credit when something is new, free when nothing is: company events
 *   =LANSARY_DOSSIER("co:01003142")           20 credits ($0.50): full company dossier summary by entity_ref or reference_token
 *   =LANSARY_SECTORS()                        free: live tender and award-winner counts for the 29 verticals
 *   =LANSARY_BALANCE()                        free: credits left on your key
 */
var LANSARY_API = 'https://mcp.lansary.com';

function lansaryKey_() {
  var k = PropertiesService.getScriptProperties().getProperty('LANSARY_API_KEY');
  if (!k) throw new Error('Add your key: Extensions > Apps Script > Project Settings > Script properties > LANSARY_API_KEY. Get one free at lansary.com/agents');
  return k;
}

function lansaryGet_(path, paid) {
  var cache = CacheService.getScriptCache();
  var ck = 'lx:' + Utilities.base64Encode(Utilities.computeDigest(Utilities.DigestAlgorithm.MD5, path));
  var hit = cache.get(ck);
  if (hit) return JSON.parse(hit);
  var headers = { 'Accept': 'application/json' };
  if (paid) { headers['Authorization'] = 'Bearer ' + lansaryKey_(); headers['Idempotency-Key'] = 'sheets-' + ck + '-' + Utilities.formatDate(new Date(), 'UTC', 'yyyyMMdd'); }
  var res = UrlFetchApp.fetch(LANSARY_API + path, { headers: headers, muteHttpExceptions: true });
  var code = res.getResponseCode();
  var body = {};
  try { body = JSON.parse(res.getContentText()); } catch (e) { body = { error: res.getContentText().slice(0, 200) }; }
  if (code === 402) throw new Error('Out of credits. Top up from US$1: ' + (body.top_up_url || body.buy_credits_url || 'lansary.com/agents'));
  if (code === 404) return { not_found: true };
  if (code >= 400) throw new Error('Lansary ' + code + ': ' + (body.error || 'request failed'));
  try { cache.put(ck, JSON.stringify(body), 21600); } catch (e) {}
  return body;
}

/** Flattens an object into [[field, value], ...] rows, one level of nesting, arrays summarised. */
function lansaryRows_(obj, prefix) {
  var out = [];
  Object.keys(obj || {}).forEach(function (k) {
    if (k === 'meta' || k === 'data_cuts') return;
    var v = obj[k], name = prefix ? prefix + '.' + k : k;
    if (v === null || v === undefined) return;
    if (Array.isArray(v)) out.push([name, v.length && typeof v[0] !== 'object' ? v.join(', ') : v.length + ' item(s)']);
    else if (typeof v === 'object') { if (!prefix) out = out.concat(lansaryRows_(v, name)); else out.push([name, JSON.stringify(v).slice(0, 300)]); }
    else out.push([name, v]);
  });
  return out.length ? out : [['result', 'no data']];
}

/** Free company search. @customfunction */
function LANSARY_SEARCH(name, limit) {
  var j = lansaryGet_('/agent/v1/search?q=' + encodeURIComponent(name) + '&limit=' + (limit || 3), false);
  var rows = [['company_name', 'entity_ref', 'reference_token', 'company_number', 'countries']];
  (j.results || []).forEach(function (r) { rows.push([r.company_name, r.entity_ref, r.reference_token, r.company_number || '', (r.countries || []).join('|')]); });
  return rows;
}

/** UK supplier status check by Companies House number (1 credit). @customfunction */
function LANSARY_STATUS(companyNumber) {
  var j = lansaryGet_('/agent/v1/assurance/status-check?company_number=' + encodeURIComponent(String(companyNumber).trim()), true);
  return j.not_found ? [['result', 'not found (not charged)']] : lansaryRows_(j);
}

/** Compliance and conduct screen by Companies House number (2 credits). @customfunction */
function LANSARY_SCREEN(companyNumber) {
  var j = lansaryGet_('/agent/v1/assurance/compliance-screen?company_number=' + encodeURIComponent(String(companyNumber).trim()), true);
  return j.not_found ? [['result', 'not found (not charged)']] : lansaryRows_(j);
}

/** Company events (UK/EU/US) for comma-separated company numbers; free when nothing is new. @customfunction */
function LANSARY_EVENTS(companies, sinceIsoDate) {
  var q = '/agent/v1/market/company-events?limit=50&companies=' + encodeURIComponent(String(companies).replace(/\s+/g, ''));
  if (sinceIsoDate) q += '&since=' + encodeURIComponent(sinceIsoDate);
  var j = lansaryGet_(q, true);
  var items = j.items || [];
  if (!items.length) return [['events', 'nothing new (not charged)']];
  var keys = Object.keys(items[0]).filter(function (k) { return typeof items[0][k] !== 'object'; }).slice(0, 8);
  return [keys].concat(items.map(function (it) { return keys.map(function (k) { return it[k]; }); }));
}

/** Full company dossier summary by entity_ref (co:01003142, sec:BA.LSE) or reference_token (20 credits). @customfunction */
function LANSARY_DOSSIER(ref) {
  ref = String(ref).trim();
  var token = /:/.test(ref) ? Utilities.base64EncodeWebSafe(ref).replace(/=+$/, '') : ref;
  var j = lansaryGet_('/agent/v1/company/ref/' + token + '/dossier', true);
  return j.not_found ? [['result', 'not found (not charged)']] : lansaryRows_(j);
}

/** Live counts for the 29 verticals (free). @customfunction */
function LANSARY_SECTORS() {
  var j = lansaryGet_('/agent/v1/market/sectors', false);
  return [['sector', 'open_tenders', 'award_winners']].concat((j.sectors || []).map(function (s) { return [s.sector, s.open_tenders, s.award_winners]; }));
}

/** Credits left on your key (free). @customfunction */
function LANSARY_BALANCE() {
  var res = UrlFetchApp.fetch(LANSARY_API + '/agent/v1/keys/me', { headers: { Authorization: 'Bearer ' + lansaryKey_() }, muteHttpExceptions: true });
  var j = JSON.parse(res.getContentText());
  return [['balance_credits', j.balance_credits], ['top_up_url', j.top_up_url || (j.top_up && j.top_up.url) || '']];
}
