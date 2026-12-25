# `clippy::needless_arbitrary_self_type` (complexity)

Group: `clippy::complexity`. Default level: warn. Added in: 1.47.0.

Message: type of `self` parameter is already by default `Self`

## What it does

The lint checks for `self` in fn parameters that
specify the `Self`-type explicitly

## Why is this bad?

Increases the amount and decreases the readability of code

## Example

```rust,no_run
enum ValType {
    I32,
    I64,
    F32,
    F64,
}

impl ValType {
    pub fn bytes(self: Self) -> usize {
        match self {
            Self::I32 | Self::F32 => 4,
            Self::I64 | Self::F64 => 8,
        }
    }
}
```

Could be rewritten as

```rust,no_run
enum ValType {
    I32,
    I64,
    F32,
    F64,
}

impl ValType {
    pub fn bytes(self) -> usize {
        match self {
            Self::I32 | Self::F32 => 4,
            Self::I64 | Self::F64 => 8,
        }
    }
}
```

Source: [`needless_arbitrary_self_type.rs`](https://github.com/rust-lang/rust/blob/1.100.1/src/tools/clippy/clippy_lints/src/needless_arbitrary_self_type.rs#L8).
