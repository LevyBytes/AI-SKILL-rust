# `clippy::negative_feature_names` (cargo)

Group: `clippy::cargo`. Default level: allow. Added in: 1.57.0.

Message: usage of a negative feature name

## What it does

Checks for negative feature names with prefix `no-` or `not-`

## Why is this bad?

Features are supposed to be additive, and negatively-named features violate it.

## Example

```toml
# The `Cargo.toml` with negative feature names
[features]
default = []
no-abc = []
not-def = []

```

Use instead:

```toml
[features]
default = ["abc", "def"]
abc = []
def = []

```

Source: [`cargo/mod.rs`](https://github.com/rust-lang/rust/blob/1.100.1/src/tools/clippy/clippy_lints/src/cargo/mod.rs#L122).
