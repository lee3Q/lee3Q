## What does this PR do?

When an update would leave a plugin active without adding a Python workspace member, Hermes scans every profile twice to decide whether the staged plugin will be active.

The dependency check now uses the staged state it already knows and checks the installed tree once. Both update paths still use the same activation prompt. The catalog checks on either side of a clone stay separate so a plugin disabled during the clone still needs consent.

## Related Issue

Refs #179486. This removes a duplicate selection read. #176499 reduces the cost of an individual read.

## Type of Change

- [x] 🐛 Bug fix

## Changes Made

- In `hermes_cli/plugins_transaction.py`, separate the activation prompt from the checks that decide when to ask.
- Extend the unattended update test to check both the reason for refusal and the number of profile scans.

## How to Test

1. Install a Git plugin without enabling it. In the next version, add `kind: model-provider` with no Python requirements.
2. Update it non-interactively. With 61 temporary profile homes, the CLI went from three selection reads (staged, staged, installed) to two (staged, installed). Both runs refused activation and left the installed commit intact.
3. Run the regression test. The Git pull case failed on `main` with three selection reads. The subdirectory re-clone control passed. Both cases pass with the fix.

```sh
scripts/run_tests.sh tests/hermes_cli/test_plugin_update_activation_consent.py -k test_unattended_update_that_turns_a_plugin_on_is_refused
```

All 111 targeted tests passed across the activation (31), update transaction (16), nested enable/disable (16) and core-satisfied dependency (47) suites, plus the catalog regression for disabling an official plugin during a clone. The transaction and nested suites ran with a 900-second file timeout and the nested suite used the locked PM cache.

`scripts/check` passed 20 of 21 checks, including Ruff and code health. The remaining check timed out after 300 seconds while generating the upstream type-check baseline. Running `ty` on `plugins_transaction.py` on both revisions returned the same five diagnostics on unchanged lines.

## Checklist

- [x] Read the contributing guide and searched existing PRs
- [x] Focused change with regression coverage
- [x] Tested on Debian 13 with Python 3.14
- [x] No new dependencies, configuration, tools or public APIs
