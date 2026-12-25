# Output comparison with `.stderr` and `.stdout` snapshots

UI tests store the expected output from the compiler in `.stderr` and `.stdout`
snapshots next to the test.
You normally generate these files with the `--bless`
CLI option, and then inspect them manually to verify they contain what you expect.

The output is normalized to ignore unwanted differences, see the
[Normalization](normalization.md) section.
If the file is missing, then compiletest expects the corresponding output to be empty.

A common reason to use normalization, revisions, and most of the other following tools,
is to account for platform differences.
Consider alternatives to these tools, like
e.g. using the `extern "rust-invalid"` ABI that is invalid on every platform
instead of fixing the test to use cross-compilation and testing every possibly-invalid ABI.

There can be multiple stdout/stderr files.
The general form is:

```text
*test-name*`.`*revision*`.`*compare_mode*`.`*extension*
```

- *test-name* cannot contain dots.
  This is so that the general form of test
  output filenames have a predictable form we can pattern match on in order to
  track stray test output files.
- *revision* is the [revision](cfg-revisions.md) name.
  This is not included when not using revisions.
- *compare_mode* is the [compare mode](compare-mode-output-files.md).
  This will only be checked when the given compare mode is active.
  If the file does not exist,
  then compiletest will check for a file without the compare mode.
- *extension* is the kind of output being checked:
  - `stderr` - compiler stderr
  - `stdout` - compiler stdout
  - `run.stderr` - stderr when running the test
  - `run.stdout` - stdout when running the test
  - `64bit.stderr` - compiler stderr with `stderr-per-bitwidth` directive on a 64-bit target
  - `32bit.stderr` - compiler stderr with `stderr-per-bitwidth` directive on a 32-bit target

A simple example would be `foo.stderr` next to a `foo.rs` test.
A more complex example would be `foo.my-revision.polonius.stderr`.

There are several [directives](../test-directives/directive-syntax-and-listing.md) which will change how compiletest
will check for output files:

- `stderr-per-bitwidth` - checks separate output files based on the target pointer width.
  Consider using the `normalize-stderr` directive instead (see [Normalization](normalization.md)).
- `dont-check-compiler-stderr` - Ignores stderr from the compiler.
- `dont-check-compiler-stdout` - Ignores stdout from the compiler.
- `compare-output-by-lines` - Some tests have non-deterministic orders of output, so we need to compare by lines.

UI tests run with `-Zdeduplicate-diagnostics=no` flag, which disables rustc's
built-in diagnostic deduplication mechanism.
This means you may see some duplicate messages in the output.
This helps illuminate situations where duplicate diagnostics are being generated.

Source: [`ui`](https://github.com/rust-lang/rust/blob/1.100.1/src/doc/rustc-dev-guide/src/tests/ui.md#output-comparison).
