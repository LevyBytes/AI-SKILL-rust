# `Location`: `line` and `column`

## `line`

```rust
#[must_use]
pub const fn line(&self) -> u32
```

`impl<'a> Location<'a>`. Stable since 1.10.0; const since 1.79.0.

Returns the line number from which the panic originated.

### Examples

```rust,should_panic
use std::panic;

panic::set_hook(Box::new(|panic_info| {
    if let Some(location) = panic_info.location() {
        println!("panic occurred at line {}", location.line());
    } else {
        println!("panic occurred but can't get location information...");
    }
}));

panic!("Normal panic");
```

## `column`

```rust
#[must_use]
pub const fn column(&self) -> u32
```

`impl<'a> Location<'a>`. Stable since 1.25.0; const since 1.79.0.

Returns the column from which the panic originated.

### Examples

```rust,should_panic
use std::panic;

panic::set_hook(Box::new(|panic_info| {
    if let Some(location) = panic_info.location() {
        println!("panic occurred at column {}", location.column());
    } else {
        println!("panic occurred but can't get location information...");
    }
}));

panic!("Normal panic");
```

Source: [`location.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/core/src/panic/location.rs#L272).
