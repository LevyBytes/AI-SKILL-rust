# Adding new tests

- Open when deciding between a UI test, a doctest, a library unit test and a more specialized suite. [Adding new tests: which kind to add](choosing-a-kind-of-test.md).
- Open when creating a first test under `tests/ui` and producing its `.stderr` with `--bless`. [UI test walkthrough, steps 1 and 2: add a file and generate its expected output](ui-test-walkthrough-add-and-bless.md).
- Open when the new UI test lacks `//~ ERROR` comments or its `.stderr` file must be judged before the pull request. [UI test walkthrough, steps 3 to 5: annotate errors, review the output and check other tests](ui-test-walkthrough-annotate-and-review.md).
- Open when writing the first lines of a test file so that a later reader knows its purpose and issue number. [Comment explaining what the test is about](comment-explaining-the-test.md).
- Open when filtering these pages by name or keyword. [Topic catalog](topics.json).
