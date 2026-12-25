# Walkthrough: find an `E-needs-test` issue and reproduce it

## Walkthrough: adding a new test

This chapter gives an example of a small change that you could make as your first contribution to Rust,
using [rust#59333](https://github.com/rust-lang/rust/issues/59333) and [rust#161442](https://github.com/rust-lang/rust/issues/161442) as an example.

## Find an `E-needs-test` issue to work on

See ["What should I work on?"](../../getting-started/what-should-i-work-on.md) for a list of possible tasks you could try out.
Here, we've chosen an `E-needs-test` issue: 
[rust#59333](https://github.com/rust-lang/rust/issues/59333).
This is an especially good fit because it has an example
[directly in the issue](https://github.com/rust-lang/rust/issues/59333#issuecomment-555973113),
without needing additional work from you to minimize the bug.
Of course, it's always very helpful for you to take `E-needs-test` that *doesn't* have a minimal example and create one.

## Reproduce the issue

The example here was posted in 2019, fully 7 years ago (at time of writing).
Quite a lot of things change in the compiler in that period of time.
To make sure the test is still accurate, *reproduce it with the most recent compiler*.
An easy way to do this is with [play.rust-lang.org](https://play.rust-lang.org/?version=nightly) on the `nightly` branch,
or [rust.godbolt.org](https://rust.godbolt.org/) with `rustc nightly`.
You can also use `rustc +nightly` locally if you need complicated setup that isn't possible on Playground.

Source: [`test`](https://github.com/rust-lang/rust/blob/1.100.1/src/doc/rustc-dev-guide/src/walkthroughs/test.md).
