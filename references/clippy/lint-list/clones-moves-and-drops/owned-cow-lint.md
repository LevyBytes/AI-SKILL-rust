# `clippy::owned_cow` (style)

Group: `clippy::style`. Default level: warn. Added in: 1.87.0.

Message: needlessly owned Cow type

## What it does

Detects needlessly owned `Cow` types.

## Why is this bad?

The borrowed types are usually more flexible, in that e.g. a
`Cow<'_, str>` can accept both `&str` and `String` while
`Cow<'_, String>` can only accept `&String` and `String`. In
particular, `&str` is more general, because it allows for string
literals while `&String` can only be borrowed from a heap-owned
`String`).

## Known Problems

The lint does not check for usage of the type. There may be external
interfaces that require the use of an owned type.

At least the `CString` type also has a different API than `CStr`: The
former has an `as_bytes` method which the latter calls `to_bytes`.
There is no guarantee that other types won't gain additional methods
leading to a similar mismatch.

In addition, the lint only checks for the known problematic types
`String`, `Vec<_>`, `CString`, `OsString` and `PathBuf`. Custom types
that implement `ToOwned` will not be detected.

## Example

```rust,no_run
let wrogn: std::borrow::Cow<'_, Vec<u8>>;
```

Use instead:

```rust,no_run
let right: std::borrow::Cow<'_, [u8]>;
```

## Configuration

- [`avoid-breaking-exported-api`](../../configuration/lint-configuration/public-api-and-item-scope-options.md#avoid-breaking-exported-api) (default: `true`)

Source: [`types/mod.rs`](https://github.com/rust-lang/rust/blob/1.100.1/src/tools/clippy/clippy_lints/src/types/mod.rs#L159).
