# `core::os::darwin::objc`: `Class`, `objc_class` and `class!`

## `objc_class` enum

```rust
#[repr(u8)]
pub enum objc_class {
    // some variants omitted
}
```

`core::os::darwin::objc::objc_class`. Nightly-only: `darwin_objc`.

Equivalent to Objective-C’s `struct objc_class` type.

### Trait implementations

```rust
impl Debug for objc_class
```

## `Class` type alias

```rust
pub type Class = *mut objc_class;
```

`core::os::darwin::objc::Class`. Nightly-only: `darwin_objc`.

Equivalent to Objective-C’s `Class` type.

## `class!`

```rust
pub macro class($classname:expr) {
    ...
}
```

`core::os::darwin::objc::class`. Nightly-only: `darwin_objc`.

Gets a reference to an Objective-C class.

This macro will yield an expression of type [`Class`](#class) for the given class name string literal.

### Example

```rust,ignore
#![feature(darwin_objc)]
use core::os::darwin::objc;

let string_class = objc::class!("NSString");
```

Source: [`objc.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/core/src/os/darwin/objc.rs#L10).
