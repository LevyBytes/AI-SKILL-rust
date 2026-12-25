# `core::panic::PanicInfo` struct and the `core::panic` module

## `core::panic::PanicInfo` struct

```rust
pub struct PanicInfo<'a> { /* private fields */ }
```

`core::panic::PanicInfo`.

Stable since 1.10.0.

A struct providing information about a panic.

A `PanicInfo` structure is passed to the panic handler defined by `#[panic_handler]`.

For the type used by the panic hook mechanism in `std`, see [`std::panic::PanicHookInfo`](../../../std/panic/panic-hook-info-struct/panic-hook-info-struct.md).

### Trait implementations

```rust
impl<'a> Debug for PanicInfo<'a>
impl Display for PanicInfo<'_>
```

## `core::panic` module

Module `core::panic`. Stable since 1.41.0.

Panic support in core.

Source: [`panic_info.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/core/src/panic/panic_info.rs#L14), [`panic.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/core/src/panic.rs).
