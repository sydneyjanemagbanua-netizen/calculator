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
- Reused lab files, tests and examples: calculator.py, check.sh, Dockerfile, README.md, requirements-dev.txt, test_calculator.py, batch_calculator.py, batch_runner.py, data/, EVIDENCE.md 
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

- Common check script: scripts/check.sh Run locally using: ./scripts/check.sh The script changes to the repository root, runs python3 -m pytest -v, and stops when the test fails. CI also runs this script befoer building the contaier image.
- Prerequisites and hook installation: .git/hooks/pre-commit. The executable hook allows for the quality checks to be run automatically befoer each commit attempt. Python 3 and the project test dependencies must be installed. The pre-commit hook is located at .git/hooks/pre-commit and runs ./scripts/check.sh. The tracked hook template is hooks/pre-commit. 
INstallation instructions:
cp hooks/pre-commit .git/hooks/pre-commit
chmod +x .git/hooks/pre-commit
chmod +x hooks/pre-commit scripts/check.sh
.git/hooks/pre-commit
- Blocked commit attempt: no evidence
- Permitted commit after the fix: PDF of successful CI run, commit hash: 0bedc35.
found in: calculator/add check script and hook
- Hook limitations and independent CI checks: The pre-commit hooks provide early feedback by running tests before a commit is created. However, local hooks can be bypassed or disabled, so they cannot guarantee that every change is tested. CI independently runs the checks on github when changes are pushed or a pull request is opened. 
The hook may use the same failure case as section 2 or another case. A blocked
commit attempt has no new commit hash; identify its base commit and changes.

## 4. Native and container batch runs

- Native normal/mixed runs: 
     - Commands: python3 batch_runner.py data/normal.csv results.csv
                 python3 batch_runner.py data/mixed.csv mixed-results.csv > evidence/mixed-summary.txt 2> evidence/mixed-errors.txt
     - Outcomes: normal: Processed 6 records: 6 succeeded, 0 failed.
                 mixed:  Processed 8 records: 4 succeeded, 4 failed.
     - Saved: evidence/mixed-summary.txt, evidence/mixed-errors.txt, evidence/mixed-results.csv
- Container build/run commands and image tag: 
build commit: da0cb1277ffd0c42949646314d0e67c6ed671a83
build image: podman build -t batch-calculator:1.0 .
inspect image contents: podman run --rm batch-calculator:1.0 ls -a /app
container batch run: podman run --rm -v "$PWD:/app" batch-calculator python batch_runner.py data/normal.csv data/normal_expected.csv
smoke test: ./scripts/smoke_check.sh
Image tag: batch-calculator:1.0.
- Input/output transfer: An earlier normal batch run was run using podman run --rm -v "$PWD:/app" batch-calculator python batch_runner.py data/normal.csv data/normal_expected.csv.
The volume mount makes the repository files available inside the container at /app. This allows the container to read the input CSV and write its output where it can also be accessed.
The smoke check uses a temporary output directory monuted at /output to retrieve ND compare the generated CSV.
- Mixed-run interpretation: The mixed batch contained valid and invalid calculations. 4 of the 8 records succeeded and the others failed. The runner continued procsesing after errors, allowing later valid calculations to be completed rather than stopping the entire batch.
- Python version and Docker environment: Python 3.12.3, podman version 4.9.3

## 5. Container checks in CI during development

- Checked-out source commit and CI run: The smoke test workflow was added (2aa6fdf) and subsequently updated (734361a) to run the smoke check script through bash. The expected output test was deliberately made incorrect and corrected.
First succesful push URL: https://github.com/sydneyjanemagbanua-netizen/calculator/actions/runs/50057666027
Testing errorURL : https://github.com/sydneyjanemagbanua-netizen/calculator/actions/runs/50065571196
Fixing error URL: https://github.com/sydneyjanemagbanua-netizen/calculator/actions/runs/50066067293
- Test gate, image build and smoke-test outcomes: The CI workflow runs the python test suite first using cripts/check.sh. If the tests pass, github actions builds the container image with the tag batch-calculator:1.0. It then runs the docker smoke-check script. The final succesful run should show that all tests passed, the image built and the smoke test passed.
URL: https://github.com/sydneyjanemagbanua-netizen/calculator/actions/runs/48294840901
- Smoke fixture and expected-output check: The input fixture is smoke/smoe_test.csv and the handwritten expected output is smoke/expeced_smoke.csv. The script scripts/smoke_check.sh runs batch_runner.py inside the container and comparesits actual output against the expected csv. The fixture tests all four operatiosm, white spaces, division by zero and a successful calculation after error.
- Failure handling: The CI steps run sequentially in the same job. If the python test fail, the workflow stops before building the image or runnig the smoke test. If the image builds but the actual csv output differs from the expected output, diff returns a none-zero exit status. The smoke-check script then exits unsuccesfully, causing the CI workflow to fail. This verifies the actual output rather than relying only on the container build or runner exit stattus.

## 6. Reproduction notes

- Checkout tested during development: 34565f6
- Documented setup and commands tried: follwed the setup in README.md. test: python3 -m pytest -v
conatiner build: podman build -t batch-calculator:1.0 .
tested batch_runner, container batch runs, docker smoke_check script.
- Outcome and any limitations: The local test suite passed. The normal batch processed 6 records sucessfully, while the mixed batch processed 8 records with 4 expected errors. The container produced the same expected reuslts. The smoke check successfully detected delibereatley incorrect expected output, the workflow passed. The developmnet tests were carried out in the existing working checkout.

The final fresh checkout must test the declared release commit. Record its
outcome in `SUBMISSION.txt` after the documentation is committed, CI passes
and the final commit is tagged. Do not create another commit just to insert
that commit's own hash or CI-run URL into this file.
