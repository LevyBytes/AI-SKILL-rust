# `Location`: `file` and `file_as_c_str`

## `file`

```rust
#[must_use]
pub const fn file(&self) -> &'a str
```

`impl<'a> Location<'a>`. Stable since 1.10.0; const since 1.79.0.

Returns the name of the source file from which the panic originated.

### `&str`, not `&Path`

The returned name refers to a source path on the compiling system, but it isn't valid to
represent this directly as a `&Path`. The compiled code may run on a different system with
a different `Path` implementation than the system providing the contents and this library
does not currently have a different "host path" type.

The most surprising behavior occurs when "the same" file is reachable via multiple paths in
the module system (usually using the `#[path = "..."]` attribute or similar), which can
cause what appears to be identical code to return differing values from this function.

### Cross-compilation

This value is not suitable for passing to `Path::new` or similar constructors when the host
platform and target platform differ.

### Examples

```rust,should_panic
use std::panic;

panic::set_hook(Box::new(|panic_info| {
    if let Some(location) = panic_info.location() {
        println!("panic occurred in file '{}'", location.file());
    } else {
        println!("panic occurred but can't get location information...");
    }
}));

panic!("Normal panic");
```

## `file_as_c_str`

```rust
#[must_use]
pub const fn file_as_c_str(&self) -> &'a CStr
```

`impl<'a> Location<'a>`. Stable since 1.92.0; const since 1.92.0.

Returns the name of the source file as a nul-terminated `CStr`.

This is useful for interop with APIs that expect C/C++ `__FILE__` or
`std::source_location::file_name`, both of which return a nul-terminated `const char*`.

Source: [`location.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/core/src/panic/location.rs#L224).
