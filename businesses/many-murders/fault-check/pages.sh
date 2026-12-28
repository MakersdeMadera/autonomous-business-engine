#!/usr/bin/env bash
# Daily fault check, part 1: does the live site answer? Reads only; buys and sends nothing.
# Uses the first address because cloud sessions may not reach the domain; both serve the same site.
BASE="${BASE:-https://social-game-platform.vercel.app}"
fail=0
check() { # path, wanted status, optional text that must be on the page
  local body code
  body=$(curl -s -m 25 -w '\n%{http_code}' "$BASE$1") || { echo "FAULT $1 no answer"; fail=1; return; }
  code=${body##*$'\n'}
  if [ "$code" != "$2" ]; then echo "FAULT $1 answered $code, wanted $2"; fail=1; return; fi
  if [ -n "$3" ] && ! grep -q "$3" <<<"$body"; then echo "FAULT $1 lacks \"$3\""; fail=1; return; fi
  echo "ok    $1"
}
check / 200
check /games/omerta 200
check /checkout/omerta 200 "securely on Stripe"   # the line shown only while real payments are on
check /big-night 200
check /terms 200
check /refunds 200
check /help 200
check /privacy 200
check /data-deletion 200
check /ig 200
check /api/tick 200
check /no-such-page-fault-check 404
exit $fail
