# `deref_nullptr` lint (deny by default)

The `deref_nullptr` lint detects when a null pointer is dereferenced,
which causes [undefined behavior](../../../language/unsafety/behavior-considered-undefined.md).

## Example

```rust,compile_fail
# #![allow(unused)]
use std::ptr;
unsafe {
    let x = &*ptr::null::<i32>();
    let x = ptr::addr_of!(*ptr::null::<i32>());
    let x = *(0 as *const i32);
}
```

This will produce:

```text
error: dereferencing a null pointer
 --> lint_example.rs:5:14
  |
5 |     let x = &*ptr::null::<i32>();
  |              ^^^^^^^^^^^^^^^^^^^ this code causes undefined behavior when executed
  |
  = note: `#[deny(deref_nullptr)]` on by default


error: dereferencing a null pointer
 --> lint_example.rs:7:13
  |
7 |     let x = *(0 as *const i32);
  |             ^^^^^^^^^^^^^^^^^^ this code causes undefined behavior when executed
```

## Explanation

Dereferencing a null pointer causes [undefined behavior](../../../language/unsafety/behavior-considered-undefined.md) if it is accessed
(loaded from or stored to).

Source: [`deny-by-default`](https://doc.rust-lang.org/1.100.1/rustc/lints/listing/deny-by-default.html#deref-nullptr).
