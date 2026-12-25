# `manual_readme`: a `package.readme` value that Cargo would infer

- Group: `pedantic`
- Level: `allow`
- Minimal [`package.rust-version`](../the-manifest-format/rust-version/field-and-its-uses.md): `1.79.0`

## What it does

Checks for `package.readme` fields that can be inferred.

See also [`package.readme` reference documentation](../the-manifest-format/description-readme-keywords-and-categories.md#the-readme-field).

## Why is this bad?

Adds boilerplate.

## Drawbacks

It might not be obvious if they named their file correctly.

## Example

```toml
[package]
name = "foo"
readme = "README.md"
```

Should be written as:

```toml
[package]
name = "foo"
```

Source: [`lints`](https://doc.rust-lang.org/1.100.1/cargo/reference/lints.html#manual_readme).
