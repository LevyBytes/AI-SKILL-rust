# `Option`: optional pointers instead of null

## Options and pointers ("nullable" pointers)

Rust's pointer types must always point to a valid location; there are
no "null" references. Instead, Rust has *optional* pointers, like
the optional owned box, [`Option<Box<T>>`](option-enum/option-enum.md).

The following example uses [`Option`](option-enum/option-enum.md) to create an optional box of
[`i32`](../primitive-types/integer-types/signed-types.md). Notice that in order to use the inner [`i32`](../primitive-types/integer-types/signed-types.md) value, the
`check_optional` function first needs to use pattern matching to
determine whether the box has a value (i.e., it is [`Some(...)`](option-enum/option-enum.md)) or
not ([`None`](option-enum/option-enum.md)).

```rust
let optional = None;
check_optional(optional);

let optional = Some(Box::new(9000));
check_optional(optional);

fn check_optional(optional: Option<Box<i32>>) {
    match optional {
        Some(p) => println!("has value {p}"),
        None => println!("has no value"),
    }
}
```

Source: [`option.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/core/src/option.rs).
