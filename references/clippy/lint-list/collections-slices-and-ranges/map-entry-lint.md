# `clippy::map_entry` (perf)

Group: `clippy::perf`. Default level: warn. Added in: pre 1.29.0.

Message: use of `contains_key` followed by `insert` on a `HashMap` or `BTreeMap`

## What it does

Checks for usage of `contains_key` + `insert` on `HashMap`
or `BTreeMap`.

## Why is this bad?

Using `entry` is more efficient.

## Known problems

The suggestion may have type inference errors in some cases. e.g.

```rust,no_run
let mut map = std::collections::HashMap::new();
let _ = if !map.contains_key(&0) {
    map.insert(0, 0)
} else {
    None
};
```

## Example

```rust,no_run
# use std::collections::HashMap;
# let mut map = HashMap::new();
# let k = 1;
# let v = 1;
if !map.contains_key(&k) {
    map.insert(k, v);
}
```

Use instead:

```rust,no_run
# use std::collections::HashMap;
# let mut map = HashMap::new();
# let k = 1;
# let v = 1;
map.entry(k).or_insert(v);
```

Source: [`entry.rs`](https://github.com/rust-lang/rust/blob/1.100.1/src/tools/clippy/clippy_lints/src/entry.rs#L18).
