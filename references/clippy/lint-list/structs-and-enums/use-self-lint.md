# `clippy::use_self` (nursery)

Group: `clippy::nursery`. Default level: allow. Added in: pre 1.29.0.

Message: unnecessary structure name repetition whereas `Self` is applicable

## What it does

Checks for unnecessary repetition of structure name when a
replacement with `Self` is applicable.

## Why is this bad?

Unnecessary repetition. Mixed use of `Self` and struct
name
feels inconsistent.

## Known problems

- Unaddressed false negative in fn bodies of trait implementations

## Example

```rust,no_run
struct Foo;
impl Foo {
    fn new() -> Foo {
        Foo {}
    }
}
```

could be

```rust,no_run
struct Foo;
impl Foo {
    fn new() -> Self {
        Self {}
    }
}
```

## Configuration

- [`msrv`](../../configuration/lint-configuration/msrv.md) (default: `current version`)
- [`recursive-self-in-type-definitions`](../../configuration/lint-configuration/code-style/item-order-and-self-in-type-definitions.md#recursive-self-in-type-definitions): Whether the type itself in a struct or enum should be replaced with `Self` when encountering recursive types. (default: `true`)

Source: [`use_self.rs`](https://github.com/rust-lang/rust/blob/1.100.1/src/tools/clippy/clippy_lints/src/use_self.rs#L21).
