# Profile-guided optimization (PGO): what it is and how it is tested

`rustc` supports doing profile-guided optimization (PGO).
This chapter describes what PGO is and how the support for it is implemented in `rustc`.

## What is profiled-guided optimization?

The basic concept of PGO is to collect data about the typical execution of
a program (e.g. which branches it is likely to take) and then use this data
to inform optimizations such as inlining, machine-code layout,
register allocation, etc.

There are different ways of collecting data about a program's execution.
One is to run the program inside a profiler (such as `perf`) and another
is to create an instrumented binary, that is, a binary that has data
collection built into it, and run that.
The latter usually provides more accurate data.

## Testing PGO

Since the PGO workflow spans multiple compiler invocations most testing happens
in [run-make tests](https://github.com/rust-lang/rust/tree/HEAD/tests/run-make) (the relevant tests have `pgo` in their name).
There is also a [codegen test](https://github.com/rust-lang/rust/blob/HEAD/tests/codegen-llvm/pgo-instrumentation.rs) that checks that some expected
instrumentation artifacts show up in LLVM IR.

## Additional information

Clang's documentation contains a good overview on [PGO in LLVM](https://clang.llvm.org/docs/UsersManual.html#profile-guided-optimization).

Source: [`profile-guided-optimization`](https://github.com/rust-lang/rust/blob/1.100.1/src/doc/rustc-dev-guide/src/profile-guided-optimization.md).
