# Building a corpus, effective fuzzing and existing projects

## Building a corpus

When building a corpus, be sure to avoid collecting tests that are already known to crash rustc.
A fuzzer that is seeded with such tests is more likely to
generate bugs with the same root cause.
The simplest way to avoid this is to loop over each file in the corpus, see if it causes an
ICE, and remove it if so.

To build a corpus, you may want to use:

- The rustc/rust-analyzer/clippy test suites (or even source code) --- though avoid
  tests that are already known to cause failures, which often begin with comments
  like `//@ failure-status: 101` or `//@ known-bug: #NNN`.
- The already-fixed ICEs in the archived [Glacier](https://github.com/rust-lang/glacier) repository --- though
  avoid the unfixed ones in `ices/`!

## Effective fuzzing

When fuzzing rustc, you may want to avoid generating machine code, since this
is mostly done by LLVM.
Try `--emit=mir` instead.

A variety of compiler flags can uncover different issues.
`-Zmir-opt-level=4` will turn on MIR optimization passes that are not run by default, potentially
uncovering interesting bugs.
`-Zvalidate-mir` can help uncover such bugs.

If you're fuzzing a compiler you built, you may want to build it with `-C target-cpu=native` or even PGO/BOLT to squeeze out a few more executions per second.
Of course, it's best to try multiple build configurations and see
what actually results in superior throughput.

You may want to build rustc from source with debug assertions to find
additional bugs, though this can slow down fuzzing by
requiring extra work for every execution.
To enable debug assertions, add this to `bootstrap.toml` when compiling rustc:

```toml
rust.debug-assertions = true
```

ICEs that require debug assertions to reproduce should be tagged
[`requires-debug-assertions`](https://github.com/rust-lang/rust/labels/requires-debug-assertions).

## Existing projects

- [fuzz-rustc](https://github.com/dwrensha/fuzz-rustc) demonstrates how to fuzz rustc with libfuzzer
- [icemaker](https://github.com/matthiaskrgr/icemaker/) runs rustc and other tools on a large number of source
  files with a variety of flags to catch ICEs
- [tree-splicer](https://github.com/langston-barrett/tree-splicer/) generates new source files by combining existing
  ones while maintaining correct syntax

Source: [`fuzzing`](https://github.com/rust-lang/rust/blob/1.100.1/src/doc/rustc-dev-guide/src/fuzzing.md#building-a-corpus).
