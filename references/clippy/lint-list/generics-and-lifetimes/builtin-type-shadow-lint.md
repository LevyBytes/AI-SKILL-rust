# `clippy::builtin_type_shadow` (style)

Group: `clippy::style`. Default level: warn. Added in: pre 1.29.0.

Message: shadowing a builtin type

## What it does

Warns if a generic shadows a built-in type.

## Why is this bad?

This gives surprising type errors.

## Example

```rust,ignore
impl<u32> Foo<u32> {
    fn impl_func(&self) -> u32 {
        42
    }
}
```

Source: [`misc_early/mod.rs`](https://github.com/rust-lang/rust/blob/1.100.1/src/tools/clippy/clippy_lints/src/misc_early/mod.rs#L16).
