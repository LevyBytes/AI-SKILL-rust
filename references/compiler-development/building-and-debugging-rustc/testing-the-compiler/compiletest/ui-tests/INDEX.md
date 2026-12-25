# UI tests

- Open when asking what belongs in `tests/ui` and which snapshot files stand next to a source file. [UI tests: introduction and general structure of a test](what-ui-tests-check-and-their-files.md).
- Open when naming snapshot files by revision, mode or bit width, or choosing when output is not compared exactly. [Output comparison with `.stderr` and `.stdout` snapshots](output-comparison.md).
- Open when paths, line numbers or sizes differ between platforms and a snapshot needs `normalize-stderr`. [Normalization of compiler output](normalization.md).
- Open when marking the line on which a diagnostic is expected and what text it must contain. [Error annotations: `//~ ERROR` and its variants](error-annotations.md).
- Open when deciding between `//~`, `//~^`, `//~|`, `//~v` and `//~?`. [Error annotation examples: on, below and above the error line](error-annotation-examples.md).
- Open when a runtime panic message or a spanless compile error must appear in the output. [`error-pattern` for messages without a span](error-pattern.md).
- Open when choosing `WARN`, `NOTE`, `HELP`, `SUGGESTION` or `RAW`, or making them optional with `dont-require-annotations`. [Diagnostic kinds (error levels) in annotations](diagnostic-kinds.md).
- Open when an expected message applies only to some revisions of the test. [`cfg` revisions in error annotations](cfg-revisions.md).
- Open when a test should compile cleanly, fail during codegen, or run and exit with a certain status. [Controlling pass/fail expectations: `check-*`, `build-*` and `run-*` directives](pass-fail-expectations.md).
- Open when adding a test for an unfixed bug so that an accidental fix is noticed. [Known bugs: the `known-bug` directive](known-bugs.md).
- Open when finding or creating the directory below `tests/ui` for a new feature's tests. [UI tests: test organization in subdirectories](test-organization.md).
- Open when verifying that a diagnostic's suggestion applies and that the corrected source compiles. [Rustfix tests: `run-rustfix` and `.fixed` files](rustfix-tests.md).
- Open when a UI test prints something else under a mode such as Polonius and needs its own `.stderr` file. [UI tests: compare modes and their output files](compare-mode-output-files.md).
- Open when a test must dump internal compiler state that ordinary Rust code cannot show. [`rustc_*` TEST attributes in UI tests](rustc-test-attributes.md).
- Open when an `unused` or similar lint stays silent in a test because the harness passes `-A` flags. [UI test mode preset lint levels](preset-lint-levels.md).
- Open when filtering these pages by name or keyword. [Topic catalog](topics.json).
