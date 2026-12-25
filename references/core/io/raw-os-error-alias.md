# `std::io::RawOsError` type alias

```rust
pub type RawOsError = i32;
```

`std::io::RawOsError`, also `core::io::RawOsError`. Nightly-only: `raw_os_error_ty`.

The type of raw OS error codes.

This is an [`i32`](../primitive-types/integer-types/signed-types.md) on all currently supported platforms, but platforms
added in the future (such as UEFI) may use a different primitive type like
[`usize`](../primitive-types/integer-types/unsigned-types.md) or [`i16`](../primitive-types/integer-types/signed-types.md). Use `as` or [`into`](../convert/into-trait.md#into) conversions where applicable to
ensure maximum portability.

Source: [`error.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/core/src/io/error.rs#L735).
