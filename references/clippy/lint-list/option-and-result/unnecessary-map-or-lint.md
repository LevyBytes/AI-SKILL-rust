# `clippy::unnecessary_map_or` (style)

Group: `clippy::style`. Default level: warn. Added in: 1.84.0.

Message: reduce unnecessary calls to `.map_or(bool, …)` and `.map_or_else(…, …)`

## What it does

Converts some constructs mapping an enum value for equality or variant checks.

## Why is this bad?

Calls such as `opt.map_or(false, |val| val == 5)` are needlessly long and cumbersome,
and can be reduced to, for example, `opt == Some(5)` assuming `opt` implements `PartialEq`.
Also, calls such as `opt.map_or(true, |val| val == 5)` can be reduced to
`opt.is_none_or(|val| val == 5)`.
Calls that map the two variants of a `Result` to opposite boolean constants can be
reduced to `is_ok()` or `is_err()`.
This lint offers readability and conciseness improvements.

## Example

```rust,no_run
pub fn a(x: Option<i32>, result: Result<i32, i32>) -> (bool, bool, bool) {
    (
        x.map_or(false, |n| n == 5),
        x.map_or(true, |n| n > 5),
        result.map_or_else(|_| false, |_| true),
    )
}
```

Use instead:

```rust,no_run
pub fn a(x: Option<i32>, result: Result<i32, i32>) -> (bool, bool, bool) {
    (
        x == Some(5),
        x.is_none_or(|n| n > 5),
        result.is_ok(),
    )
}
```

Source: [`methods/mod.rs`](https://github.com/rust-lang/rust/blob/1.100.1/src/tools/clippy/clippy_lints/src/methods/mod.rs#L4506).
