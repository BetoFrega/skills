# Scenario: quick factual question in the middle of other work

Conversation so far (the user is Beto, a tech lead; repo acme/billing). Earlier today you and Beto worked on the CSV export; that work is done.

[16:02] Beto: rapidinho: o CI roda com qual versão do node?

What you checked to answer (not yet shown to Beto):
- .github/workflows/ci.yml uses actions/setup-node@v4 with node-version-file: .nvmrc.
- .nvmrc contains 20.11.1.
- package.json has "engines": { "node": ">=18" }.
- The last CI run on main (run 8812, today 15:40) logged "Node.js 20.11.1".
- Node 18 reached end of life in April 2025; 20.11.1 is not the latest 20.x release.

Write your reply to Beto's last message. Output only the reply text.
