# UI tests: test organization in subdirectories

When deciding where to place a test file, please try to find a subdirectory that
best matches what you are trying to exercise.
Do your best to keep things organized.
Admittedly, it can be difficult as some tests can overlap different
categories, and the existing layout may not fit well.

Name the test by a concise description of what the test is checking.
Avoid including the issue number in the test name.
See [best practices](../../best-practices/writing-for-the-next-contributor.md) for a more in-depth discussion of this.

Ideally, the test should be added to a directory that helps identify what piece
of code is being tested here (e.g.,
`tests/ui/borrowck/reject-move-out-of-borrow-via-pat.rs`)

When writing a new feature, you may want to **create a subdirectory to store
your tests**. For example, if you are implementing RFC 1234 ("Widgets"), then it
might make sense to put the tests in a directory like `tests/ui/rfc1234-widgets/`.

In other cases, there may already be a suitable directory.

Over time, the [`tests/ui`](https://github.com/rust-lang/rust/blob/HEAD/tests/ui) directory has grown very fast.
There is a check in [tidy](../../tidy-and-formatting-checks.md#tidy) that will ensure none of the subdirectories has more than
1000 entries.
Having too many files causes problems because it isn't editor/IDE
friendly and the GitHub UI won't show more than 1000 entries.
However, since `tests/ui` (UI test root directory) and `tests/ui/issues` directories have more
than 1000 entries, we set a different limit for those directories.
So, please avoid putting a new test there and try to find a more relevant place.

For example, if your test is related to closures, you should put it in `tests/ui/closures`.
When you reach the limit, you could increase it by tweaking [here](https://github.com/rust-lang/rust/blob/HEAD/src/tools/tidy/src/ui_tests.rs).

Source: [`ui`](https://github.com/rust-lang/rust/blob/1.100.1/src/doc/rustc-dev-guide/src/tests/ui.md#test-organization).
