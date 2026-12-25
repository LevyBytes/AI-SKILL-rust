# `clippy::default_union_representation` (restriction)

Group: `clippy::restriction`. Default level: allow. Added in: 1.60.0.

Message: unions without a `#[repr(C)]` attribute

## What it does

Displays a warning when a union is declared with the default representation (without a `#[repr(C)]` attribute).

## Why restrict this?

Unions in Rust have unspecified layout by default, despite many people thinking that they
lay out each field at the start of the union (like C does). That is, there are no guarantees
about the offset of the fields for unions with multiple non-ZST fields without an explicitly
specified layout. These cases may lead to undefined behavior in unsafe blocks.

## Example

```rust,no_run
union Foo {
    a: i32,
    b: u32,
}

fn main() {
    let _x: u32 = unsafe {
        Foo { a: 0_i32 }.b // Undefined behavior: `b` is allowed to be padding
    };
}
```

Use instead:

```rust,no_run
#[repr(C)]
union Foo {
    a: i32,
    b: u32,
}

fn main() {
    let _x: u32 = unsafe {
        Foo { a: 0_i32 }.b // Now defined behavior, this is just an i32 -> u32 transmute
    };
}
```

Source: [`default_union_representation.rs`](https://github.com/rust-lang/rust/blob/1.100.1/src/tools/clippy/clippy_lints/src/default_union_representation.rs#L8).
