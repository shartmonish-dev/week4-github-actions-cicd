# Security Notes

- Do not commit passwords, API keys, access tokens, private keys, or `.env` files.
- The included CI workflow requires no credentials and does not publish images.
- If secrets are needed in a future workflow, add them in GitHub Actions repository secrets and reference them without printing their values.
- Use scoped, revocable tokens and rotate any credential that may have been exposed.
