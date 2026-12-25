# `clippy::missing_trait_methods` (restriction)

Group: `clippy::restriction`. Default level: allow. Added in: 1.66.0.

Message: trait implementation uses default provided method

## What it does

Checks if a provided method is used implicitly by a trait
implementation.

## Why restrict this?

To ensure that a certain implementation implements every method; for example,
a wrapper type where every method should delegate to the corresponding method of
the inner type's implementation.

This lint should typically be enabled on a specific trait `impl` item
rather than globally.

## Example

```rust,no_run
trait Trait {
    fn required();

    fn provided() {}
}

# struct Type;
#[warn(clippy::missing_trait_methods)]
impl Trait for Type {
    fn required() { /* ... */ }
}
```

Use instead:

```rust,no_run
trait Trait {
    fn required();

    fn provided() {}
}

# struct Type;
#[warn(clippy::missing_trait_methods)]
impl Trait for Type {
    fn required() { /* ... */ }

    fn provided() { /* ... */ }
}
```

Source: [`missing_trait_methods.rs`](https://github.com/rust-lang/rust/blob/1.100.1/src/tools/clippy/clippy_lints/src/missing_trait_methods.rs#L11).
