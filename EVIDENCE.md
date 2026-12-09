# Coursework evidence

Use these headings to organise your own results and explanations. Replace
bracketed prompts and remove unused prompts. Supplied headings are permitted
reuse; the evidence and explanation must be your own. Refer to short saved
logs rather than pasting entire CI logs.

Staff will not open your private GitHub repository. Save PR pages and CI
runs as PDFs or screenshots, with short log excerpts, in `evidence/` and
give their paths below alongside the URLs.

Complete and commit this file with your other documentation before the final
release checks. Record the final release hash, CI run and fresh-checkout outcome
in the separately submitted `SUBMISSION.txt`, outside the repository, and
submit the final CI run as a separate PDF or screenshot.

## 1. Starting point and Git review

- Starting commit: 53892b744496e70cad09c90f88cdcade7efe5ecc
- Reused lab files, tests and examples: calculator.py, check.sh, Dockerfile, exam.uraz, math_exam.py, README.md, REQUIREMENTS.md, requirements-dev.txt, run.sh, test_calculator.py, batch_calculator.py, batch_runner.py, data/, EVIDENCE.md 
- Feature branch and PR: 
      - Branch: coursework-v2 
      - URL: https://github.com/sydneyjanemagbanua-netizen/calculator/pull/6
      - Saved: evidence/pull-request-github.pdf
- Self-review: ci.yml was updated to include the coursework-v2 branch. batch_calculator.py was updated to test for errors and to call the functions from calculator.py to carry out the equations. test_batch_calculator.py was updated to include test cases for each operation, and to test for errors.

## 2. Test failure, diagnosis and fix

Plan this before fixing the chosen missing requirement or defect. An initially
missing feature is acceptable; retain the test in the final suite.

- Requirement and retained test: R1, test_batch_calculator.py/test_process_calculation
- Expected result and actual failure: Expected: "OK", 8, "" Actual: NotImplementedError
- Before/fix commits: dfa4a10f05534d6270a236d6662ce6ccfe671bb3/824a636b29bd126fd13b1546f2f58fd513ec9516
- Failing/passing local runs: 
      - Command: python3 -m pytest -v
      - Before fix: 1 failed, test_process_calculation failed with NotImplementedError
        Saved: evidence/local-before.txt
      - After fix: All tests passed
        Saved: evidence/local-after.txt
- Failing/passing CI runs: 
      - Before: https://github.com/sydneyjanemagbanua-netizen/calculator/actions/runs/47641476156, commit:dfa4a10f05534d6270a236d6662ce6ccfe671bb3
        Saved: evidence/ci-before.png evidence/before-commit.txt
      - After: https://github.com/sydneyjanemagbanua-netizen/calculator/actions/runs/47649381235, commit: 824a636b29bd126fd13b1546f2f58fd513ec9516
        Saved: evidence/ci-after.png evidence/fix-commit.txt
- CI diagnosis: 
      - Event: Push to coursework-v2
      - Runs on: python -m pytest -v
      - Failed: Error: Process completed with exit code 1.
      - Log: FAILED test_batch_calculator.py::test_process_calculation - NotImplementedError: Complete process_calculation for the coursework
- Cause and implementation fix: 
      - IN batch_calculator, the function was not implemented with the necessary steps to carry out add, subtract, multiply, divide. Changed and updated it to include these functions and o return errors for zero division, ensuring the numberis within the given range and that it was not more than 3 decimal places. The test itself was not changed, only process_calculation in batch_calculator.py

## 3. Repeatable checks and local hook

- Common check script: [path and invocation used locally and in CI]
- Prerequisites and hook installation: [commands or README reference]
- Blocked commit attempt: [short transcript, base commit and working-tree state]
- Permitted commit after the fix: [short transcript and resulting hash]
- Hook limitations and independent CI checks: [your explanation]

The hook may use the same failure case as section 2 or another case. A blocked
commit attempt has no new commit hash; identify its base commit and changes.

## 4. Native and container batch runs

- Native normal/mixed runs: 
     - Commands: python3 batch_runner.py data/normal.csv results.csv
                 python3 batch_runner.py data/mixed.csv mixed-results.csv > evidence/mixed-summary.txt 2> evidence/mixed-errors.txt
     - Outcomes: normal: Processed 6 records: 6 succeeded, 0 failed.
                 mixed:  Processed 8 records: 4 succeeded, 4 failed.
     - Saved: evidence/mixed-summary.txt, evidence/mixed-errors.txt, evidence/mixed-results.csv
- Container build/run commands and image tag: [PENDING: README reference or commands]
- Input/output transfer: [PENDING: how files enter and leave the container]
- Mixed-run interpretation: [summary, one error and later successful records]
- Python version and Docker environment: Python 3.12.3, podman version 4.9.3

## 5. Container checks in CI during development

- Checked-out source commit and CI run: [hash, URL and saved file in evidence/]
- Test gate, image build and smoke-test outcomes: [steps and results]
- Smoke fixture and expected-output check: [paths and what is asserted]
- Failure handling: [why failed tests stop the build and wrong output fails CI]

## 6. Reproduction notes

- Checkout tested during development: [commit]
- Documented setup and commands tried: [README reference]
- Outcome and any limitations: [your results]

The final fresh checkout must test the declared release commit. Record its
outcome in `SUBMISSION.txt` after the documentation is committed, CI passes
and the final commit is tagged. Do not create another commit just to insert
that commit's own hash or CI-run URL into this file.
