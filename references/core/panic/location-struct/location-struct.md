# `std::panic::Location` struct

`std::panic::Location`, also `core::panic::Location`.

```rust
pub struct Location<'a> { /* private fields */ }
```

Stable since 1.10.0.

A struct containing information about the location of a panic.

This structure is created by [`PanicHookInfo::location()`](../../../std/panic/panic-hook-info-struct/location.md) and [`PanicInfo::location()`](../panic-info-struct/location.md).

## Examples

```rust,should_panic
use std::panic;

panic::set_hook(Box::new(|panic_info| {
    if let Some(location) = panic_info.location() {
        println!("panic occurred in file '{}' at line {}", location.file(), location.line());
    } else {
        println!("panic occurred but can't get location information...");
    }
}));

panic!("Normal panic");
```

## Comparisons

Comparisons for equality and ordering are made in file, line, then column priority.
Files are compared as strings, not `Path`, which could be unexpected.
See [`Location::file`](file-and-file-as-c-str.md#file)'s documentation for more discussion.

## Trait implementations

```rust
impl<'a> Copy for Location<'a>
impl<'a> Clone for Location<'a>
impl PartialEq for Location<'_>
impl Eq for Location<'_>
impl Ord for Location<'_>
impl PartialOrd for Location<'_>
impl Hash for Location<'_>
impl Debug for Location<'_>
impl Display for Location<'_>
impl Send for Location<'_>
impl Sync for Location<'_>
```

Source: [`location.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/core/src/panic/location.rs#L39).
