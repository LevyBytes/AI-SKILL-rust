# `core::os::darwin::objc`: `SEL`, `objc_selector` and `selector!`

## `objc_selector` enum

```rust
#[repr(u8)]
pub enum objc_selector {
    // some variants omitted
}
```

`core::os::darwin::objc::objc_selector`. Nightly-only: `darwin_objc`.

Equivalent to Objective-C’s `struct objc_selector` type.

### Trait implementations

```rust
impl Debug for objc_selector
```

## `SEL` type alias

```rust
pub type SEL = *mut objc_selector;
```

`core::os::darwin::objc::SEL`. Nightly-only: `darwin_objc`.

Equivalent to Objective-C’s `SEL` type.

## `selector!`

```rust
pub macro selector($methname:expr) {
    ...
}
```

`core::os::darwin::objc::selector`. Nightly-only: `darwin_objc`.

Gets a reference to an Objective-C selector.

This macro will yield an expression of type `SEL` for the given method name string literal.

It is similar to Objective-C’s `@selector` directive.

### Examples

```rust,ignore
#![feature(darwin_objc)]
use core::os::darwin::objc;

let alloc_sel = objc::selector!("alloc");
let init_sel = objc::selector!("initWithCString:encoding:");
```

Source: [`objc.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/core/src/os/darwin/objc.rs#L35).
