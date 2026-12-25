# `clippy::redundant_feature_names` (cargo)

Group: `clippy::cargo`. Default level: allow. Added in: 1.57.0.

Message: usage of a redundant feature name

## What it does

Checks for feature names with prefix `use-`, `with-` or suffix `-support`

## Why is this bad?

These prefixes and suffixes have no significant meaning.

## Example

```toml
# The `Cargo.toml` with feature name redundancy
[features]
default = ["use-abc", "with-def", "ghi-support"]
use-abc = []  // redundant
with-def = []   // redundant
ghi-support = []   // redundant
```

Use instead:

```toml
[features]
default = ["abc", "def", "ghi"]
abc = []
def = []
ghi = []
```

Source: [`cargo/mod.rs`](https://github.com/rust-lang/rust/blob/1.100.1/src/tools/clippy/clippy_lints/src/cargo/mod.rs#L152).
