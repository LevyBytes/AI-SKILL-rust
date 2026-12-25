# `PanicInfo`: `message`, the `PanicMessage` type and deprecated `payload`

## `message`

```rust
#[must_use]
pub fn message(&self) -> PanicMessage<'_>
```

`impl<'a> PanicInfo<'a>`. Stable since 1.81.0.

The message that was given to the `panic!` macro.

### Example

The type returned by this method implements `Display`, so it can
be passed directly to [`write!()`](../../macros/write-macro.md) and similar macros.

```rust,ignore
#[panic_handler]
fn panic_handler(panic_info: &PanicInfo<'_>) -> ! {
    write!(DEBUG_OUTPUT, "panicked: {}", panic_info.message());
    loop {}
}
```

## `payload`

```rust
pub fn payload(&self) -> &(dyn Any + Send)
```

`impl<'a> PanicInfo<'a>`. Stable since 1.10.0. Deprecated since 1.81.0: this never returns anything useful.

Returns the payload associated with the panic.

On this type, `core::panic::PanicInfo`, this method never returns anything useful.
It only exists because of compatibility with [`std::panic::PanicHookInfo`](../../../std/panic/panic-hook-info-struct/panic-hook-info-struct.md),
which used to be the same type.

See [`std::panic::PanicHookInfo::payload`](../../../std/panic/panic-hook-info-struct/payload-and-payload-as-str.md#payload).

## `PanicMessage` struct

```rust
pub struct PanicMessage<'a> { /* private fields */ }
```

`core::panic::PanicMessage`. Stable since 1.81.0.

A message that was given to the `panic!()` macro.

The [`Display`](../../fmt/display-trait.md) implementation of this type will format the message with the arguments
that were given to the `panic!()` macro.

See [`PanicInfo::message`](#message).

### `as_str`

```rust
#[must_use]
pub const fn as_str(&self) -> Option<&'static str>
```

`impl<'a> PanicMessage<'a>`. Stable since 1.81.0; const since 1.84.0.

Gets the formatted message, if it has no arguments to be formatted at runtime.

This can be used to avoid allocations in some cases.

#### Guarantees

For `panic!("just a literal")`, this function is guaranteed to
return `Some("just a literal")`.

For most cases with placeholders, this function will return `None`.

See [`fmt::Arguments::as_str`](../../fmt/arguments-struct/as-str.md) for details.

### Trait implementations

```rust
impl Display for PanicMessage<'_>
impl Debug for PanicMessage<'_>
```

Source: [`panic_info.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/core/src/panic/panic_info.rs#L61).
