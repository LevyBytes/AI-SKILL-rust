# `clippy::iter_kv_map` (complexity)

Group: `clippy::complexity`. Default level: warn. Added in: 1.66.0.

Message: iterating on map using `iter` when `keys` or `values` would do

## What it does

Checks for iterating a map (`HashMap` or `BTreeMap`) and
ignoring either the keys or values.

## Why is this bad?

Readability. There are `keys` and `values` methods that
can be used to express that we only need the keys or the values.

## Example

```rust,no_run
# use std::collections::HashMap;
let map: HashMap<u32, u32> = HashMap::new();
let values = map.iter().map(|(_, value)| value).collect::<Vec<_>>();
```

Use instead:

```rust,no_run
# use std::collections::HashMap;
let map: HashMap<u32, u32> = HashMap::new();
let values = map.values().collect::<Vec<_>>();
```

## Configuration

- [`msrv`](../../configuration/lint-configuration/msrv.md) (default: `current version`)

Source: [`methods/mod.rs`](https://github.com/rust-lang/rust/blob/1.100.1/src/tools/clippy/clippy_lints/src/methods/mod.rs#L1352).
