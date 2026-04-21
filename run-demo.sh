#!/usr/bin/env bash
set -euo pipefail

cd "$(dirname "$0")"

python3 mock-api/server.py &
SERVER_PID=$!
trap 'kill $SERVER_PID >/dev/null 2>&1 || true' EXIT

sleep 1

if ! command -v jmeter >/dev/null 2>&1; then
  echo "jmeter is not installed. Start the mock API with: python3 mock-api/server.py"
  echo "Then run: jmeter -n -t test-plans/account-summary-baseline.jmx -l results/account-summary-results.jtl -e -o results/dashboard"
  exit 0
fi

jmeter -n -t test-plans/account-summary-baseline.jmx -l results/account-summary-results.jtl -e -o results/dashboard
