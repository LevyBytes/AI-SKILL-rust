# `#[track_caller]`: motivating example and history

## Implicit caller location

Approved in [RFC 2091](https://github.com/rust-lang/rfcs/blob/master/text/2091-inline-semantic.md), this feature enables the accurate reporting of caller location during panics
initiated from functions like `Option::unwrap`, `Result::expect`, and `Index::index`.
This feature adds the [`#[track_caller]`](../../../../language/attributes/code-generation/the-track-caller-attribute.md#the-track_caller-attribute) attribute for functions, the
[`caller_location`](../../../../core/intrinsics/caller-location-return-address-and-rustc-peek.md) intrinsic, and the stabilization-friendly
[`core::panic::Location::caller`](../../../../core/panic/location-struct/caller.md) wrapper.

## Motivating example

Take this example program:

```rust
fn main() {
    let foo: Option<()> = None;
    foo.unwrap(); // this should produce a useful panic message!
}
```

Prior to Rust 1.42, panics like this `unwrap()` printed a location in core:

```
$ rustc +1.41.0 example.rs; example.exe
thread 'main' panicked at 'called `Option::unwrap()` on a `None` value',...core\macros\mod.rs:15:40
note: run with `RUST_BACKTRACE=1` environment variable to display a backtrace.
```

As of 1.42, we get a much more helpful message:

```
$ rustc +1.42.0 example.rs; example.exe
thread 'main' panicked at 'called `Option::unwrap()` on a `None` value', example.rs:3:5
note: run with `RUST_BACKTRACE=1` environment variable to display a backtrace
```

These error messages are achieved through a combination of changes to `panic!` internals to make use
of `core::panic::Location::caller` and a number of `#[track_caller]` annotations in the standard
library which propagate caller information.

## Background/history

Broadly speaking, this feature's goal is to improve common Rust error messages without breaking
stability guarantees, requiring modifications to end-user source, relying on platform-specific
debug-info, or preventing user-defined types from having the same error-reporting benefits.

Improving the output of these panics has been a goal of proposals since at least mid-2016 (see
[non-viable alternatives](https://github.com/rust-lang/rfcs/blob/master/text/2091-inline-semantic.md#non-viable-alternatives) in the approved RFC for details).
It took two more years until RFC 2091 was approved,
much of its [rationale](https://github.com/rust-lang/rfcs/blob/master/text/2091-inline-semantic.md#rationale) for this feature's design having been discovered through the
discussion around several earlier proposals.

The design in the original RFC limited itself to implementations that could be done inside the
compiler at the time without significant refactoring.
However in the year and a half between the approval of the RFC and the actual implementation work,
a [revised design](https://github.com/rust-lang/rust/issues/47809#issuecomment-443538059) was proposed and written up on the tracking issue.
During the course of implementing that, it was also discovered that an
implementation was possible without modifying the number of arguments in a function's MIR, which
would simplify later stages and unlock use in traits.

Because the RFC's implementation strategy could not readily support traits, the semantics were not
originally specified.
They have since been implemented following the path which seemed most correct
to the author and reviewers.

Source: [`implicit-caller-location`](https://github.com/rust-lang/rust/blob/1.100.1/src/doc/rustc-dev-guide/src/backend/implicit-caller-location.md).
