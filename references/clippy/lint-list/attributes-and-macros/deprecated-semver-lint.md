# `clippy::deprecated_semver` (correctness)

Group: `clippy::correctness`. Default level: deny. Added in: pre 1.29.0.

Message: use of `#[deprecated(since = "x")]` where x is not semver

## What it does

Checks for `#[deprecated]` annotations with a `since`
field that is not a valid semantic version. Also allows "TBD" to signal
future deprecation.

## Why is this bad?

For checking the version of the deprecation, it must be
a valid semver. Failing that, the contained information is useless.

## Example

```rust,no_run
#[deprecated(since = "forever")]
fn something_else() { /* ... */ }
```

Source: [`attrs/mod.rs`](https://github.com/rust-lang/rust/blob/1.100.1/src/tools/clippy/clippy_lints/src/attrs/mod.rs#L164).
