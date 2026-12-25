# `clippy::set_contains_or_insert` (nursery)

Group: `clippy::nursery`. Default level: allow. Added in: 1.81.0.

Message: call to `<set>::contains` followed by `<set>::insert`

## What it does

Checks for usage of `contains` to see if a value is not present
in a set like `HashSet` or `BTreeSet`, followed by an `insert`.

## Why is this bad?

Using just `insert` and checking the returned `bool` is more efficient.

## Known problems

In case the value that wants to be inserted is borrowed and also expensive or impossible
to clone. In such a scenario, the developer might want to check with `contains` before inserting,
to avoid the clone. In this case, it will report a false positive.

## Example

```rust
use std::collections::HashSet;
let mut set = HashSet::new();
let value = 5;
if !set.contains(&value) {
    set.insert(value);
    println!("inserted {value:?}");
}
```

Use instead:

```rust
use std::collections::HashSet;
let mut set = HashSet::new();
let value = 5;
if set.insert(&value) {
    println!("inserted {value:?}");
}
```

Source: [`set_contains_or_insert.rs`](https://github.com/rust-lang/rust/blob/1.100.1/src/tools/clippy/clippy_lints/src/set_contains_or_insert.rs#L12).
