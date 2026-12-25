# `clippy::if_then_some_else_none` (restriction)

Group: `clippy::restriction`. Default level: allow. Added in: 1.53.0.

Message: Finds if-else that could be written using either `bool::then` or `bool::then_some`

## What it does

Checks for if-else that could be written using either `bool::then` or `bool::then_some`.

## Why restrict this?

Looks a little redundant. Using `bool::then` is more concise and incurs no loss of clarity.
For simple calculations and known values, use `bool::then_some`, which is eagerly evaluated
in comparison to `bool::then`.

## Example

```rust,no_run
# let v = vec![0];
let a = if v.is_empty() {
    println!("true!");
    Some(42)
} else {
    None
};
```

Could be written:

```rust,no_run
# let v = vec![0];
let a = v.is_empty().then(|| {
    println!("true!");
    42
});
```

## Configuration

- [`msrv`](../../configuration/lint-configuration/msrv.md) (default: `current version`)

Source: [`if_then_some_else_none.rs`](https://github.com/rust-lang/rust/blob/1.100.1/src/tools/clippy/clippy_lints/src/if_then_some_else_none.rs#L17).
