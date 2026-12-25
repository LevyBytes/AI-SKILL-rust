# `suspicious_double_ref_op` lint (warn by default)

The `suspicious_double_ref_op` lint checks for usage of `.clone()`/`.borrow()`/`.deref()`
on an `&&T` when `T: !Deref/Borrow/Clone`, which means the call will return the inner `&T`,
instead of performing the operation on the underlying `T` and can be confusing.

## Example

```rust
# #![allow(unused)]
struct Foo;
let foo = &&Foo;
let clone: &Foo = foo.clone();
```

This will produce:

```text
warning: using `.clone()` on a double reference, which returns `&Foo` instead of cloning the inner type
 --> lint_example.rs:5:22
  |
5 | let clone: &Foo = foo.clone();
  |                      ^^^^^^^^
  |
  = note: `#[warn(suspicious_double_ref_op)]` on by default
```

## Explanation

Since `Foo` doesn't implement `Clone`, running `.clone()` only dereferences the double
reference, instead of cloning the inner type which should be what was intended.

Source: [`warn-by-default`](https://doc.rust-lang.org/1.100.1/rustc/lints/listing/warn-by-default.html#suspicious-double-ref-op).
