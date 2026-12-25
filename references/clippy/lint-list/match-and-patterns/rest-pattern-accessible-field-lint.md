# `clippy::rest_pattern_accessible_field` (restriction)

Group: `clippy::restriction`. Default level: allow. Added in: 1.99.0.

Message: rest pattern (`..`) used for accessible field

## What it does

Disallow the use of rest patterns for accessible fields

## Why restrict this?

It might lead to unhandled fields when the struct changes.

## Example

```rust,no_run
struct S {
    a: u8,
    b: u8,
    c: u8,
}

let s = S { a: 1, b: 2, c: 3 };

let S { a, b, .. } = s;
```

Use instead:

```rust,no_run
struct S {
    a: u8,
    b: u8,
    c: u8,
}

let s = S { a: 1, b: 2, c: 3 };

let S { a, b, c: _ } = s;
```

Source: [`rest_when_destructuring_struct.rs`](https://github.com/rust-lang/rust/blob/1.100.1/src/tools/clippy/clippy_lints/src/rest_when_destructuring_struct.rs#L9).
