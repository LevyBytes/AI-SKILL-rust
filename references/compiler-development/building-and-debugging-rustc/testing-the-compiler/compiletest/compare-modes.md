# Compare modes: `--compare-mode` for whole suites

Compiletest can be run in different modes, called _compare modes_,
which can be used to compare the behavior of all tests with different compiler flags enabled.
This can help highlight what differences might appear with certain flags,
and check for any problems that might arise.

To run the tests in a different mode, you need to pass the `--compare-mode` CLI flag:

```bash
./x test tests/ui --compare-mode=next-solver
```

The possible compare modes are:

- `polonius` - Runs with Polonius with `-Zpolonius=next`.
- `next-solver` - Runs with the next trait solver with `-Znext-solver`.
- `next-solver-coherence` - Runs coherence with the next trait solver with `-Znext-solver=coherence`.
- `split-dwarf` - Runs with unpacked split-DWARF with `-Csplit-debuginfo=unpacked`.
- `split-dwarf-single` - Runs with packed split-DWARF with `-Csplit-debuginfo=packed`.

See [UI compare modes](ui-tests/compare-mode-output-files.md) for more information about how UI
tests support different output for different modes.

In CI, compare modes are only used in one Linux builder, and only with the following settings:

- `tests/debuginfo`: Uses `split-dwarf` mode.
  This helps ensure that none of the debuginfo tests are affected when enabling split-DWARF.

Note that compare modes are separate to [revisions](revisions.md).
All revisions are tested when running `./x test tests/ui`,
however compare-modes must be manually run individually via the `--compare-mode` flag.

Source: [`compiletest`](https://github.com/rust-lang/rust/blob/1.100.1/src/doc/rustc-dev-guide/src/tests/compiletest.md#compare-modes).
