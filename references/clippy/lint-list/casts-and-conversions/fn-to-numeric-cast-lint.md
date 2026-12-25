# `clippy::fn_to_numeric_cast` (style)

Group: `clippy::style`. Default level: warn. Added in: pre 1.29.0.

Message: casting a function pointer to a numeric type other than `usize`

## What it does

Checks for casts of function pointers to something other than `usize`.

## Why is this bad?

Casting a function pointer to anything other than `usize`/`isize` is
not portable across architectures. If the target type is too small the
address would be truncated, and target types larger than `usize` are
unnecessary.

Casting to `isize` also doesn't make sense, since addresses are never
signed.

## Example

```rust,no_run
fn fun() -> i32 { 1 }
let _ = fun as i64;
```

Use instead:

```rust,no_run
# fn fun() -> i32 { 1 }
let _ = fun as usize;
```

Source: [`casts/mod.rs`](https://github.com/rust-lang/rust/blob/1.100.1/src/tools/clippy/clippy_lints/src/casts/mod.rs#L542).
