# Minimization and extra credit after filing an ICE

## Extra credit

Here are a few things you can do to help the Rust project after filing an ICE:

- [Bisect](https://rust-lang.github.io/cargo-bisect-rustc/) the bug to figure out when it was introduced.
  If you find the regressing PR / commit, you can mark the issue with the label `S-has-bisection`.
  If not, consider applying `E-needs-bisection` instead.
- Fix "distractions": problems with the test case that don't contribute to
  triggering the ICE, such as syntax errors or borrow-checking errors
- Minimize the test case (see below).
  If successful, you can label the issue with `S-has-mcve`.
  Otherwise, you can apply `E-needs-mcve`.
- Add the minimal test case to the rust-lang/rust repo as a [crash test](../../building-and-debugging-rustc/testing-the-compiler/compiletest/crash-tests.md).
  While you're at it, consider including other "untracked" crashes in your PR.
  Please don't forget to mark all relevant issues with `S-bug-has-test` once your PR is merged.

See also [applying and removing labels](https://forge.rust-lang.org/release/issue-triaging.html#applying-and-removing-labels).

## Minimization

It is helpful to carefully *minimize* the fuzzer-generated input.
When minimizing, be careful to preserve the original error, and avoid introducing
distracting problems such as syntax, type-checking, or borrow-checking errors.

There are some tools that can help with minimization.
If you're not sure how to avoid introducing syntax, type-, and borrow-checking errors while using
these tools, post both the complete and minimized test cases.
Generally,
*syntax-aware* tools give the best results in the least amount of time.
[`treereduce-rust`](https://github.com/langston-barrett/treereduce) and [picireny](https://github.com/renatahodovan/picireny) are syntax-aware.
[`halfempty`](https://github.com/googleprojectzero/halfempty) is not, but is generally a high-quality tool.

Source: [`fuzzing`](https://github.com/rust-lang/rust/blob/1.100.1/src/doc/rustc-dev-guide/src/fuzzing.md#extra-credit).
