# Mir-opt tests and `EMIT_MIR` comments

The tests in [`tests/mir-opt`](https://github.com/rust-lang/rust/tree/HEAD/tests/mir-opt) check parts of the generated MIR to make sure it
is generated correctly and is doing the expected optimizations.
Check out the [MIR Optimizations](../../../mir-to-binaries/mir-optimizations.md) chapter for more.

Compiletest will build the test with several flags to dump the MIR output and
set a baseline for optimizations:

* `-Copt-level=1`
* `-Zdump-mir=all`
* `-Zmir-opt-level=4`
* `-Zvalidate-mir`
* `-Zdump-mir-exclude-pass-number`

The test should be annotated with `// EMIT_MIR` comments that specify files that
will contain the expected MIR output.
You can use `x test --bless` to create the initial expected files.

There are several forms the `EMIT_MIR` comment can take:

- `// EMIT_MIR $MIR_PATH.mir` - This will check that the given filename matches
  the exact output from the MIR dump.
  For example,
  `my_test.main.SimplifyCfg-elaborate-drops.after.mir` will load that file from
  the test directory, and compare it against the dump from rustc.

  Checking the "after" file (which is after optimization) is useful if you are
  interested in the final state after an optimization.
  Some rare cases may want to use the "before" file for completeness.

- `// EMIT_MIR $MIR_PATH.diff` - where `$MIR_PATH` is the filename of the MIR dump,
  such as `my_test_name.my_function.EarlyOtherwiseBranch`.
  Compiletest will diff the `.before.mir` and `.after.mir` files,
  and compare the diff output to the expected `.diff` file from the `EMIT_MIR` comment.

  This is useful if you want to see how an optimization changes the MIR.

- `// EMIT_MIR $MIR_PATH.dot` - When using specific flags that dump additional
  MIR data (e.g. `-Z dump-mir-graphviz` to produce `.dot` files), this will
  check that the output matches the given file.

By default 32 bit and 64 bit targets use the same dump files, which can be
problematic in the presence of pointers in constants or other bit width dependent things.
In that case you can add `// EMIT_MIR_FOR_EACH_BIT_WIDTH` to your test,
causing separate files to be generated for 32bit and 64bit systems.

Source: [`compiletest`](https://github.com/rust-lang/rust/blob/1.100.1/src/doc/rustc-dev-guide/src/tests/compiletest.md#mir-opt-tests).
