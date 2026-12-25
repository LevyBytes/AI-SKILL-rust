# `std::panic::PanicHookInfo` struct

`std::panic::PanicHookInfo`.

```rust
pub struct PanicHookInfo<'a> { /* private fields */ }
```

Stable since 1.81.0.

A struct providing information about a panic.

`PanicHookInfo` structure is passed to a panic hook set by the [`set_hook`](../set-hook-and-take-hook.md) function.

## Examples

```rust,should_panic
use std::panic;

panic::set_hook(Box::new(|panic_info| {
    println!("panic occurred: {panic_info}");
}));

panic!("critical system failure");
```

## Trait implementations

```rust
impl<'a> Debug for PanicHookInfo<'a>
impl Display for PanicHookInfo<'_>
```

Source: [`panic.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/std/src/panic.rs#L42).
