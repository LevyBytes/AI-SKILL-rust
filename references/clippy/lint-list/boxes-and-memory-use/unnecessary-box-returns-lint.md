# `clippy::unnecessary_box_returns` (pedantic)

Group: `clippy::pedantic`. Default level: allow. Added in: 1.70.0.

Message: Needlessly returning a Box

## What it does

Checks for a return type containing a `Box<T>` where `T` implements `Sized`

The lint ignores `Box<T>` where `T` is larger than `unnecessary_box_size`,
as returning a large `T` directly may be detrimental to performance.

## Why is this bad?

It's better to just return `T` in these cases. The caller may not need
the value to be boxed, and it's expensive to free the memory once the
`Box<T>` been dropped.

## Example

```rust,no_run
fn foo() -> Box<String> {
    Box::new(String::from("Hello, world!"))
}
```

Use instead:

```rust,no_run
fn foo() -> String {
    String::from("Hello, world!")
}
```

## Configuration

- [`avoid-breaking-exported-api`](../../configuration/lint-configuration/public-api-and-item-scope-options.md#avoid-breaking-exported-api) (default: `true`)
- [`unnecessary-box-size`](../../configuration/lint-configuration/size-and-complexity-limits/stack-array-future-and-boxing-sizes.md#unnecessary-box-size): The byte size a `T` in `Box<T>` can have, below which it triggers the `clippy::unnecessary_box` lint (default: `128`)

Source: [`unnecessary_box_returns.rs`](https://github.com/rust-lang/rust/blob/1.100.1/src/tools/clippy/clippy_lints/src/unnecessary_box_returns.rs#L10).
