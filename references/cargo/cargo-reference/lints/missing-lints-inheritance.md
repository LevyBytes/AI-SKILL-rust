# `missing_lints_inheritance`: a member without `lints.workspace = true`

- Group: `suspicious`
- Level: `warn`
- Minimal [`package.rust-version`](../the-manifest-format/rust-version/field-and-its-uses.md): `1.79.0`

## What it does

Checks for packages without a `lints` table while `workspace.lints` is present.

## Why is this bad?

Many people mistakenly think that `workspace.lints` is implicitly inherited when it is not.

## Example

```toml
[workspace.lints.cargo]
```

Should be written as:

```toml
[workspace.lints.cargo]

[lints]
workspace = true
```

or make it explicit that you don't intend to inherit by adding an empty `[lints]` table:

```toml
[workspace.lints.cargo]

[lints]
```

Source: [`lints`](https://doc.rust-lang.org/1.100.1/cargo/reference/lints.html#missing_lints_inheritance).
