# `std::any::type_name` and `type_name_of_val`

## `type_name`

```rust
#[must_use]
pub fn type_name<T: ?Sized>() -> &'static str
```

`std::any::type_name`, also `core::any::type_name`. Stable since 1.38.0; const is nightly-only: `const_type_name`.

Returns the name of a type as a string slice.

### Note

This is intended for diagnostic use. The exact contents and format of the
string returned are not specified, other than being a best-effort
description of the type. For example, amongst the strings
that `type_name::<Option<String>>()` might return are `"Option<String>"` and
`"std::option::Option<std::string::String>"`.

The returned string must not be considered to be a unique identifier of a
type as multiple types may map to the same type name. Similarly, there is no
guarantee that all parts of a type will appear in the returned string. In
addition, the output may change between versions of the compiler. For
example, lifetime specifiers were omitted in some earlier versions.

The current implementation uses the same infrastructure as compiler
diagnostics and debuginfo, but this is not guaranteed.

### Examples

```rust
assert_eq!(
    std::any::type_name::<Option<String>>(),
    "core::option::Option<alloc::string::String>",
);
```

## `type_name_of_val`

```rust
#[must_use]
pub fn type_name_of_val<T: ?Sized>(_val: &T) -> &'static str
```

`std::any::type_name_of_val`, also `core::any::type_name_of_val`. Stable since 1.76.0; const is nightly-only: `const_type_name`.

Returns the type name of the pointed-to value as a string slice.

This is the same as `type_name::<T>()`, but can be used where the type of a
variable is not easily available.

### Note

Like [`type_name`](#type_name), this is intended for diagnostic use and the exact output is not
guaranteed. It provides a best-effort description, but the output may change between
versions of the compiler.

In short: use this for debugging, avoid using the output to affect program behavior. More
information is available at [`type_name`](#type_name).

Additionally, this function does not resolve trait objects. This means that
`type_name_of_val(&7u32 as &dyn Debug)` may return `"dyn Debug"`, but will not return `"u32"`
at this time.

### Examples

Prints the default integer and float types.

```rust
use std::any::type_name_of_val;

let s = "foo";
let x: i32 = 1;
let y: f32 = 1.0;

assert!(type_name_of_val(&s).contains("str"));
assert!(type_name_of_val(&x).contains("i32"));
assert!(type_name_of_val(&y).contains("f32"));
```

Source: [`any.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/core/src/any.rs#L905).
