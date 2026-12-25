# `clippy::iter_over_hash_type` (restriction)

Group: `clippy::restriction`. Default level: allow. Added in: 1.76.0.

Message: iterating over unordered hash-based types (`HashMap` and `HashSet`)

## What it does

This is a restriction lint which prevents the use of hash types (i.e., `HashSet` and `HashMap`) in for loops.

## Why restrict this?

Because hash types are unordered, when iterated through such as in a `for` loop, the values are returned in
an undefined order. As a result, on redundant systems this may cause inconsistencies and anomalies.
In addition, the unknown order of the elements may reduce readability or introduce other undesired
side effects.

## Example

```rust,no_run
    let my_map = std::collections::HashMap::<i32, String>::new();
    for (key, value) in my_map { /* ... */ }
```

Use instead:

```rust,no_run
    let my_map = std::collections::HashMap::<i32, String>::new();
    let mut keys = my_map.keys().clone().collect::<Vec<_>>();
    keys.sort();
    for key in keys {
        let value = &my_map[key];
    }
```

Source: [`iter_over_hash_type.rs`](https://github.com/rust-lang/rust/blob/1.100.1/src/tools/clippy/clippy_lints/src/iter_over_hash_type.rs#L7).
