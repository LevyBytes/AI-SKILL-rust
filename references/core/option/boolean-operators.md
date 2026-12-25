# `Option`: truth tables of `and`, `or`, `xor`, `and_then` and `or_else`

## Boolean operators

These methods treat the [`Option`](option-enum/option-enum.md) as a boolean value, where [`Some`](option-enum/option-enum.md)
acts like [`true`](../primitive-types/bool-type/bool-type.md) and [`None`](option-enum/option-enum.md) acts like [`false`](../primitive-types/bool-type/bool-type.md). There are two
categories of these methods: ones that take an [`Option`](option-enum/option-enum.md) as input, and
ones that take a function as input (to be lazily evaluated).

The [`and`](option-enum/and-and-and-then.md#and), [`or`](option-enum/or-and-or-else.md#or), and [`xor`](option-enum/xor.md) methods take another [`Option`](option-enum/option-enum.md) as
input, and produce an [`Option`](option-enum/option-enum.md) as output. Only the [`and`](option-enum/and-and-and-then.md#and) method can
produce an [`Option<U>`](option-enum/option-enum.md) value having a different inner type `U` than
[`Option<T>`](option-enum/option-enum.md).

| method  | self      | input     | output    |
|---------|-----------|-----------|-----------|
| [`and`](option-enum/and-and-and-then.md#and) | `None`    | (ignored) | `None`    |
| [`and`](option-enum/and-and-and-then.md#and) | `Some(x)` | `None`    | `None`    |
| [`and`](option-enum/and-and-and-then.md#and) | `Some(x)` | `Some(y)` | `Some(y)` |
| [`or`](option-enum/or-and-or-else.md#or)  | `None`    | `None`    | `None`    |
| [`or`](option-enum/or-and-or-else.md#or)  | `None`    | `Some(y)` | `Some(y)` |
| [`or`](option-enum/or-and-or-else.md#or)  | `Some(x)` | (ignored) | `Some(x)` |
| [`xor`](option-enum/xor.md) | `None`    | `None`    | `None`    |
| [`xor`](option-enum/xor.md) | `None`    | `Some(y)` | `Some(y)` |
| [`xor`](option-enum/xor.md) | `Some(x)` | `None`    | `Some(x)` |
| [`xor`](option-enum/xor.md) | `Some(x)` | `Some(y)` | `None`    |

The [`and_then`](option-enum/and-and-and-then.md#and_then) and [`or_else`](option-enum/or-and-or-else.md#or_else) methods take a function as input, and
only evaluate the function when they need to produce a new value. Only
the [`and_then`](option-enum/and-and-and-then.md#and_then) method can produce an [`Option<U>`](option-enum/option-enum.md) value having a
different inner type `U` than [`Option<T>`](option-enum/option-enum.md).

| method       | self      | function input | function result | output    |
|--------------|-----------|----------------|-----------------|-----------|
| [`and_then`](option-enum/and-and-and-then.md#and_then) | `None`    | (not provided) | (not evaluated) | `None`    |
| [`and_then`](option-enum/and-and-and-then.md#and_then) | `Some(x)` | `x`            | `None`          | `None`    |
| [`and_then`](option-enum/and-and-and-then.md#and_then) | `Some(x)` | `x`            | `Some(y)`       | `Some(y)` |
| [`or_else`](option-enum/or-and-or-else.md#or_else)  | `None`    | (not provided) | `None`          | `None`    |
| [`or_else`](option-enum/or-and-or-else.md#or_else)  | `None`    | (not provided) | `Some(y)`       | `Some(y)` |
| [`or_else`](option-enum/or-and-or-else.md#or_else)  | `Some(x)` | (not provided) | (not evaluated) | `Some(x)` |

This is an example of using methods like [`and_then`](option-enum/and-and-and-then.md#and_then) and [`or`](option-enum/or-and-or-else.md#or) in a
pipeline of method calls. Early stages of the pipeline pass failure
values ([`None`](option-enum/option-enum.md)) through unchanged, and continue processing on
success values ([`Some`](option-enum/option-enum.md)). Toward the end, [`or`](option-enum/or-and-or-else.md#or) substitutes an error
message if it receives [`None`](option-enum/option-enum.md).

```rust
# use std::collections::BTreeMap;
let mut bt = BTreeMap::new();
bt.insert(20u8, "foo");
bt.insert(42u8, "bar");
let res = [0u8, 1, 11, 200, 22]
    .into_iter()
    .map(|x| {
        // `checked_sub()` returns `None` on error
        x.checked_sub(1)
            // same with `checked_mul()`
            .and_then(|x| x.checked_mul(2))
            // `BTreeMap::get` returns `None` on error
            .and_then(|x| bt.get(&x))
            // Substitute an error message if we have `None` so far
            .or(Some(&"error!"))
            .copied()
            // Won't panic because we unconditionally used `Some` above
            .unwrap()
    })
    .collect::<Vec<_>>();
assert_eq!(res, ["error!", "error!", "foo", "error!", "bar"]);
```

Source: [`option.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/core/src/option.rs).
