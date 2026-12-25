# `clippy::from_over_into` (style)

Group: `clippy::style`. Default level: warn. Added in: 1.51.0.

Message: Warns on implementations of `Into<..>` to use `From<..>`

## What it does

Searches for implementations of the `Into<..>` trait and suggests to implement `From<..>` instead.

## Why is this bad?

According the std docs implementing `From<..>` is preferred since it gives you `Into<..>` for free where the reverse isn't true.

## Example

```rust,no_run
struct StringWrapper(String);

impl Into<StringWrapper> for String {
    fn into(self) -> StringWrapper {
        StringWrapper(self)
    }
}
```

Use instead:

```rust,no_run
struct StringWrapper(String);

impl From<String> for StringWrapper {
    fn from(s: String) -> StringWrapper {
        StringWrapper(s)
    }
}
```

## Configuration

- [`msrv`](../../configuration/lint-configuration/msrv.md) (default: `current version`)

Source: [`from_over_into.rs`](https://github.com/rust-lang/rust/blob/1.100.1/src/tools/clippy/clippy_lints/src/from_over_into.rs#L21).
