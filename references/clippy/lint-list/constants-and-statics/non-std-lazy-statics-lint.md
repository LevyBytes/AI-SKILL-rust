# `clippy::non_std_lazy_statics` (pedantic)

Group: `clippy::pedantic`. Default level: allow. Added in: 1.86.0.

Message: lazy static that could be replaced by `std::sync::LazyLock`

## What it does

Lints when `once_cell::sync::Lazy` or `lazy_static!` are used to define a static variable,
and suggests replacing such cases with `std::sync::LazyLock` instead.

Note: This lint will not trigger in crate with `no_std` context, or with MSRV < 1.80.0. It
also will not trigger on `once_cell::sync::Lazy` usage in crates which use other types
from `once_cell`, such as `once_cell::race::OnceBox`.

## Why restrict this?

- Reduces the need for an extra dependency
- Enforce convention of using standard library types when possible

## Example

```rust,ignore
lazy_static! {
    static ref FOO: String = "foo".to_uppercase();
}
static BAR: once_cell::sync::Lazy<String> = once_cell::sync::Lazy::new(|| "BAR".to_lowercase());
```

Use instead:

```rust,ignore
static FOO: std::sync::LazyLock<String> = std::sync::LazyLock::new(|| "FOO".to_lowercase());
static BAR: std::sync::LazyLock<String> = std::sync::LazyLock::new(|| "BAR".to_lowercase());
```

## Configuration

- [`msrv`](../../configuration/lint-configuration/msrv.md) (default: `current version`)

Source: [`non_std_lazy_statics.rs`](https://github.com/rust-lang/rust/blob/1.100.1/src/tools/clippy/clippy_lints/src/non_std_lazy_statics.rs#L16).
