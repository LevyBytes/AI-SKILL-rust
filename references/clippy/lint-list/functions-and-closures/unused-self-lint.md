# `clippy::unused_self` (pedantic)

Group: `clippy::pedantic`. Default level: allow. Added in: 1.40.0.

Message: methods that contain a `self` argument but don't use it

## What it does

Checks methods that contain a `self` argument but don't use it

## Why is this bad?

It may be clearer to define the method as an associated function instead
of an instance method if it doesn't require `self`.

## Example

```rust,ignore
struct A;
impl A {
    fn method(&self) {}
}
```

Could be written:

```rust,ignore
struct A;
impl A {
    fn method() {}
}
```

## Configuration

- [`avoid-breaking-exported-api`](../../configuration/lint-configuration/public-api-and-item-scope-options.md#avoid-breaking-exported-api) (default: `true`)

Source: [`unused_self.rs`](https://github.com/rust-lang/rust/blob/1.100.1/src/tools/clippy/clippy_lints/src/unused_self.rs#L8).
