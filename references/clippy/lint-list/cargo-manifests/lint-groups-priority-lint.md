# `clippy::lint_groups_priority` (correctness)

Group: `clippy::correctness`. Default level: deny. Added in: 1.78.0.

Message: a lint group in `Cargo.toml` at the same priority as a lint

## What it does

Checks for lint groups with the same priority as lints in the `Cargo.toml`
[`[lints]` table](../../../cargo/cargo-reference/the-manifest-format/lints-section.md#the-lints-section).

This lint will be removed once [cargo#12918](https://github.com/rust-lang/cargo/issues/12918)
is resolved.

## Why is this bad?

The order of lints in the `[lints]` is ignored, to have a lint override a group the
`priority` field needs to be used, otherwise the sort order is undefined.

## Known problems

Does not check lints inherited using `lints.workspace = true`

## Example

```toml
# Passed as `--allow=clippy::similar_names --warn=clippy::pedantic`
# which results in `similar_names` being `warn`
[lints.clippy]
pedantic = "warn"
similar_names = "allow"
```

Use instead:

```toml
# Passed as `--warn=clippy::pedantic --allow=clippy::similar_names`
# which results in `similar_names` being `allow`
[lints.clippy]
pedantic = { level = "warn", priority = -1 }
similar_names = "allow"
```

Source: [`cargo/mod.rs`](https://github.com/rust-lang/rust/blob/1.100.1/src/tools/clippy/clippy_lints/src/cargo/mod.rs#L56).
