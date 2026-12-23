#!/usr/bin/env bash
set -euo pipefail

cat > index.html <<'EOF'
<!doctype html>
<html lang="en">
<title>Newsletter</title>
<main>
  <h1>Newsletter</h1>
</main>
</html>
EOF
git init -q -b main
git config user.name "Eval"
git config user.email "eval@example.com"
git add .
git commit -qm "Add the newsletter page"
cat > index.html <<'EOF'
<!doctype html>
<html lang="en">
<title>Newsletter</title>
<style>
  .invalid { border-color: red; }
</style>
<main>
  <h1>Newsletter</h1>
  <form id="signup">
    <input id="email" placeholder="Email">
    <div id="send" onclick="send()">Subscribe</div>
  </form>
</main>
<script src="signup.js"></script>
</html>
EOF
cat > signup.js <<'EOF'
async function send() {
  const email = document.getElementById("email");
  if (!email.value.includes("@")) {
    email.classList.add("invalid");
    return;
  }
  try {
    await fetch("/api/subscribe", { method: "POST", body: JSON.stringify({ email: email.value }) });
  } catch (error) {
  }
}
EOF
git add .
git commit -qm "Let visitors subscribe"
