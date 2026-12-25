# Walkthrough: convert the issue to a test

Check out and set up the `rust-lang/rust` repo, as documented in [Quickstart](../../building-and-debugging-rustc/how-to-build-and-run-the-compiler/quickstart.md):

```console
$ git clone https://github.com/rust-lang/rust
$ cd rust
$ ./x setup compiler
$ ./x build library
```

Here, we use `compiler` as the default profile, since the bug we're fixing is related to the compiler.
If you're adding a unit test to the standard library, you'd use `./x setup library`.

This will also suggest setting up a [`.git/hooks/pre-push` check](../../building-and-debugging-rustc/suggested-workflows/installing-a-pre-push-hook.md).
This is optional, but recommended.

We also started a build in the background with `./x build library`.
Rust unfortunately takes quite a while to build,
so starting a build early lets it run in the background while you're working on other things.

See [UI tests](../../building-and-debugging-rustc/testing-the-compiler/compiletest/ui-tests/what-ui-tests-check-and-their-files.md) for a guide on adding new tests.
In rare cases, you may need a [run-make](../../building-and-debugging-rustc/testing-the-compiler/compiletest/run-make-and-build-std-tests.md#run-make-tests) or even more specialized kind of test.
See [Compiletest](../../building-and-debugging-rustc/testing-the-compiler/compiletest/what-compiletest-does.md) for more information.

In our case, our test is fairly simple:

```rust
// Save this file to `tests/ui/lint/dead-code/type-alias-used-in-impl-59333.rs`.

//@ check-pass
//! Regression test for <https://github.com/rust-lang/rust/issues/59333>.
//! A type alias used only as (part of) the self type of an impl was
//! incorrectly flagged as dead code.

#![deny(dead_code)]

struct Runner;

type RuntimeImpl = Runner;

trait Runtime {
    fn run(&mut self);
}

impl Runtime for &mut RuntimeImpl {
    fn run(&mut self) {}
}

struct Walker;

type WalkerImpl = Walker;

trait Walk {
    fn walk(&self) {}
}

impl Walk for WalkerImpl {}

fn main() {
    let mut runner = Runner;
    (&mut runner).run();
    Walker.walk();
}
```

Most of the details here don't matter too much, but note the `//@ check-pass` and `#![deny(dead_code)]` at the top.
Together, those ensure that the compiler doesn't emit a `dead_code` lint when compiling this file.

Also note the "Regression test for ..." comment.
This is *very* helpful for your reviewer, since it helps them understand what the test is doing and whether there's a simpler way to test the behavior.
Please do your best to write a complete description for the test.

Run your test.
[rust#161442](https://github.com/rust-lang/rust/issues/161442) named its test `tests/ui/lint/dead-code/type-alias-used-in-impl-59333.rs`,
so you could run:

```
./x test tests/ui/lint/dead-code/type-alias-used-in-impl-59333.rs
```

If that passes, your test is ready.

Source: [`test`](https://github.com/rust-lang/rust/blob/1.100.1/src/doc/rustc-dev-guide/src/walkthroughs/test.md#convert-the-issue-to-a-test).
