# MyMoneyTracker v1

Private local prototype for Indian personal finance. Use fictional data only until security and functional review is complete.

## Run locally

Download the repository, extract it, and run `python -m http.server 8000 --bind 127.0.0.1` in the folder. Open http://localhost:8000. Do not expose this development server to the internet.

## Storage and security

The app uses browser Web Crypto AES-GCM with PBKDF2-derived keys and stores encrypted records in localStorage. Choose a unique strong vault passphrase. Export encrypted backups and manually upload them to private Google Drive. Clearing browser storage can erase the vault; there is no password recovery. Do not commit financial data, backups or secrets.

## Limitations

No Google sign-in, automatic Drive sync, device binding, live NAVs, tax calculation engine, or push notifications yet. The parser is rule-based and requires confirmation. Rates and maturity amounts are entered manually. Recommendations are basic educational rules. The app has not undergone a security audit or full functional testing.
