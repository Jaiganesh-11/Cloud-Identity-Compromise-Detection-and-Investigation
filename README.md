# Defensive Detection and Incident Investigation of Cloud Identity Compromise: Credential Theft, Session Token Abuse and Enterprise Account Takeover

A technical paper and practical evidence repository based on a cybersecurity seminar.

## Project contents
- `Research-Paper/`: editable DOCX and PDF paper.
- `Practical-Demonstrations/Flask-Session-Token-Lab/`: supplied Flask source.
- `Practical-Demonstrations/Splunk-SIEM-Investigation/`: supplied synthetic CSV and SPL searches.
- `Screenshots/`: practical evidence images extracted from seminar slides 15–18.
- `Presentation/`: original seminar PowerPoint.

## Research focus
Credential theft, session-token replay, enterprise account takeover, SOC detection, incident investigation and response.

## Practical demonstrations
### 1. Flask token replay and revocation
The local Flask application issues a custom bearer token after successful lab authentication. It stores active tokens in memory, logs a short SHA-256 fingerprint, accepts the token at `/dashboard`, and removes it from the active-token dictionary at `/revoke`. The `X-Lab-Client` header is a simulated client label for logging; it does not bind a token to a client.

This is a controlled educational demonstration, not a production authentication system. It uses hard-coded lab credentials, in-memory storage and manual revocation. It does not implement automatic expiration or device binding.

### 2. Splunk investigation
The supplied CSV contains 20 synthetic events and 11 fields. Import it into Splunk under `index=main`, then run the searches in `investigation_queries.spl`.

The synthetic scenario for `alex.morgan` includes three failed logins from `192.0.2.77`, a subsequent password-only successful login, a session start, database discovery, query/export events affecting 8,500 records and a data-transfer event. These are training records, not actual enterprise telemetry or proof of a real data breach.

## Evidence and limitations
- The Snowflake case study is based on Mandiant's published UNC5537 investigation.
- The Flask lab is a local simulation of a custom bearer-token mechanism. It is not Flask's default signed-cookie session feature.
- The Splunk dataset is synthetic and small. Findings are illustrative and should not be represented as real incident findings.
- The project does not claim an IEEE publication or peer-reviewed validation.

## References
1. Mandiant, UNC5537 Targets Snowflake Customer Instances for Data Theft and Extortion (2024): https://cloud.google.com/blog/topics/threat-intelligence/unc5537-snowflake-data-theft-extortion
2. NIST SP 800-61 Rev. 3 (2025): https://doi.org/10.6028/NIST.SP.800-61r3
3. OWASP Session Management Cheat Sheet: https://cheatsheetseries.owasp.org/cheatsheets/Session_Management_Cheat_Sheet.html

## Author
Jaiganesh K
