#!/bin/bash
set -eu

# pytest and pytest-json-ctrf are installed in the environment image.
mkdir -p /logs/verifier

pytest /tests/test_outputs.py -q --json-ctrf /logs/verifier/ctrf.json
RET=$?
if [ $RET -eq 0 ]; then
  echo 1 > /logs/verifier/reward.txt
else
  echo 0 > /logs/verifier/reward.txt
fi
exit $RET
