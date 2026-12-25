# `clippy::manual_is_variant_and` (pedantic)

Group: `clippy::pedantic`. Default level: allow. Added in: 1.77.0.

Message: using `.map(f).unwrap_or_default()` or `.map(f) == Some/Ok(true)`, which are more succinctly expressed as `is_some_and(f)` or `is_ok_and(f)`

## What it does

Checks for usage of `option.map(f).unwrap_or_default()` and `result.map(f).unwrap_or_default()` where `f` is a function or closure that returns the `bool` type.

Also checks for equality comparisons like `option.map(f) == Some(true)` and `result.map(f) == Ok(true)`,
as well as `result.ok().is_some_and(f)`.

## Why is this bad?

Readability. These can be written more concisely as `option.is_some_and(f)` and `result.is_ok_and(f)`.

## Example

```rust,no_run
# let option = Some(1);
# let result: Result<usize, ()> = Ok(1);
option.map(|a| a > 10).unwrap_or_default();
result.map(|a| a > 10).unwrap_or_default();

option.map(|a| a > 10) == Some(true);
result.map(|a| a > 10) == Ok(true);
option.map(|a| a > 10) != Some(true);
result.map(|a| a > 10) != Ok(true);

result.ok().is_some_and(|a| a > 10);
```

Use instead:

```rust,no_run
# let option = Some(1);
# let result: Result<usize, ()> = Ok(1);
option.is_some_and(|a| a > 10);
result.is_ok_and(|a| a > 10);

option.is_some_and(|a| a > 10);
result.is_ok_and(|a| a > 10);
option.is_none_or(|a| a > 10);
!result.is_ok_and(|a| a > 10);

result.is_ok_and(|a| a > 10);
```

## Configuration

- [`msrv`](../../configuration/lint-configuration/msrv.md) (default: `current version`)

Source: [`methods/mod.rs`](https://github.com/rust-lang/rust/blob/1.100.1/src/tools/clippy/clippy_lints/src/methods/mod.rs#L1925).
