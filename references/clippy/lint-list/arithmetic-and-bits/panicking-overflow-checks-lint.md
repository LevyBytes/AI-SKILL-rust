# `clippy::panicking_overflow_checks` (correctness)

Group: `clippy::correctness`. Default level: deny. Added in: pre 1.29.0.

Message: overflow checks which will panic in debug mode

## What it does

Detects C-style underflow/overflow checks.

## Why is this bad?

These checks will, by default, panic in debug builds rather than check
whether the operation caused an overflow.

## Example

```rust,no_run
# let a = 1i32;
# let b = 2i32;
if a + b < a {
    // handle overflow
}
```

Use instead:

```rust,no_run
# let a = 1i32;
# let b = 2i32;
if a.checked_add(b).is_none() {
    // handle overflow
}
```

Or:

```rust,no_run
# let a = 1i32;
# let b = 2i32;
if a.overflowing_add(b).1 {
    // handle overflow
}
```

## Past names

- `clippy::overflow_check_conditional`

Source: [`panicking_overflow_checks.rs`](https://github.com/rust-lang/rust/blob/1.100.1/src/tools/clippy/clippy_lints/src/panicking_overflow_checks.rs#L7).
