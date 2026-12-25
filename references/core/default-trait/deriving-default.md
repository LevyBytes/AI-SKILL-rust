# `Default`: the derive, also for enums

## Derivable

This trait can be used with `#[derive]` if all of the type's fields implement
`Default`. When `derive`d, it will use the default value for each field's type.

### `enum`s

When using `#[derive(Default)]` on an `enum`, you need to choose which unit variant will be
default. You do this by placing the `#[default]` attribute on the variant.

```rust
#[derive(Default)]
enum Kind {
    #[default]
    A,
    B,
    C,
}
```

You cannot use the `#[default]` attribute on non-unit or non-exhaustive variants.

The `#[default]` attribute was stabilized in Rust 1.62.0.

## Examples

```rust
# #[allow(dead_code)]
#[derive(Default)]
struct SomeOptions {
    foo: i32,
    bar: f32,
}
```

Source: [`default.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/core/src/default.rs#L107).
