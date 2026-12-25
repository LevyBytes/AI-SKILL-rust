# `std::panic::PanicInfo` type alias

```rust
pub type PanicInfo<'a> = PanicHookInfo<'a>;
```

`std::panic::PanicInfo`. Stable since 1.10.0. Deprecated since 1.82.0: use `PanicHookInfo` instead.

A struct providing information about a panic.

`PanicInfo` has been renamed to [`PanicHookInfo`](panic-hook-info-struct/panic-hook-info-struct.md) to avoid confusion with
[`core::panic::PanicInfo`](../../core/panic/panic-info-struct/panic-info-struct.md).

Source: [`panic.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/std/src/panic.rs#L21).
