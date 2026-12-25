# `clippy::iter_filter_is_ok` (pedantic)

Group: `clippy::pedantic`. Default level: allow. Added in: 1.77.0.

Message: filtering an iterator over `Result`s for `Ok` can be achieved with `flatten`

## What it does

Checks for usage of `.filter(Result::is_ok)` that may be replaced with a `.flatten()` call.
This lint will require additional changes to the follow-up calls as it affects the type.

## Why is this bad?

This pattern is often followed by manual unwrapping of `Result`. The simplification
results in more readable and succinct code without the need for manual unwrapping.

## Example

```rust,no_run
vec![Ok::<i32, String>(1)].into_iter().filter(Result::is_ok);

```

Use instead:

```rust,no_run
vec![Ok::<i32, String>(1)].into_iter().flatten();
```

Source: [`methods/mod.rs`](https://github.com/rust-lang/rust/blob/1.100.1/src/tools/clippy/clippy_lints/src/methods/mod.rs#L1304).
