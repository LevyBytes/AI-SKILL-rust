# `PanicInfo`: `location`

```rust
#[must_use]
pub fn location(&self) -> Option<&'static Location<'static>>
```

`impl<'a> PanicInfo<'a>`. Stable since 1.10.0.

Returns information about the location from which the panic originated,
if available.

This method will currently always return [`Some`](../../option/option-enum/option-enum.md), but this may change
in future versions.

## Examples

```rust,should_panic
use std::panic;

panic::set_hook(Box::new(|panic_info| {
    if let Some(location) = panic_info.location() {
        println!("panic occurred in file '{}' at line {}",
            location.file(),
            location.line(),
        );
    } else {
        println!("panic occurred but can't get location information...");
    }
}));

panic!("Normal panic");
```

Source: [`panic_info.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/core/src/panic/panic_info.rs#L91).
