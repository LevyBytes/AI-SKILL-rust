# `std::dbg!` macro

```rust
macro_rules! dbg {
    () => { ... };
    ($val:expr $(,)?) => { ... };
    ($($val:expr),+ $(,)?) => { ... };
}
```

`std::dbg`. Stable since 1.32.0.

Prints and returns the value of a given expression for quick and dirty
debugging.

An example:

```rust
let a = 2;
let b = dbg!(a * 2) + 1;
//      ^-- prints: [src/main.rs:2:9] a * 2 = 4
assert_eq!(b, 5);
```

The macro works by using the `Debug` implementation of the type of
the given expression to print the value to [stderr](<https:/en.wikipedia.org/wiki/Standard_streams#Standard_error_(stderr)>) along with the
source location of the macro invocation as well as the source code
of the expression.

Invoking the macro on an expression moves and takes ownership of it
before returning the evaluated expression unchanged. If the type
of the expression does not implement `Copy` and you don't want
to give up ownership, you can instead borrow with `dbg!(&expr)`
for some expression `expr`.

The `dbg!` macro works exactly the same in release builds.
This is useful when debugging issues that only occur in release
builds or when debugging in release mode is significantly faster.

Note that the macro is intended as a debugging tool and therefore you
should avoid having uses of it in version control for long periods
(other than in tests and similar).
Debug output from production code is better done with other facilities
such as the [`debug!`](https://docs.rs/log/*/log/macro.debug.html) macro from the [`log`](https://crates.io/crates/log) crate.

## Stability

The exact output printed by this macro should not be relied upon
and is subject to future changes.

## Panics

Panics if writing to `io::stderr` fails.

Source: [`macros.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/std/src/macros.rs#L358).
