# `clippy::manual_non_exhaustive` (style)

Group: `clippy::style`. Default level: warn. Added in: 1.45.0.

Message: manual implementations of the non-exhaustive pattern can be simplified using #\[non_exhaustive\]

## What it does

Checks for manual implementations of the non-exhaustive pattern.

## Why is this bad?

Using the #[non_exhaustive] attribute expresses better the intent
and allows possible optimizations when applied to enums.

## Example

```rust,no_run
struct S {
    pub a: i32,
    pub b: i32,
    _c: (),
}

enum E {
    A,
    B,
    #[doc(hidden)]
    _C,
}

struct T(pub i32, pub i32, ());
```

Use instead:

```rust,no_run
#[non_exhaustive]
struct S {
    pub a: i32,
    pub b: i32,
}

#[non_exhaustive]
enum E {
    A,
    B,
}

#[non_exhaustive]
struct T(pub i32, pub i32);
```

## Configuration

- [`msrv`](../../configuration/lint-configuration/msrv.md) (default: `current version`)

Source: [`manual_non_exhaustive.rs`](https://github.com/rust-lang/rust/blob/1.100.1/src/tools/clippy/clippy_lints/src/manual_non_exhaustive.rs#L16).
