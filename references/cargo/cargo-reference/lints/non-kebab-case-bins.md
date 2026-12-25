# `non_kebab_case_bins`: binary names that are not kebab-case

- Group: `pedantic`
- Level: `allow`
- Minimal [`package.rust-version`](../the-manifest-format/rust-version/field-and-its-uses.md): `1.79.0`

## What it does

Detect binary names, explicit and implicit, that are not kebab-case

## Why is this bad?

Kebab-case binary names is a common convention among command line tools.

## Drawbacks

It would be disruptive to existing users to change the binary name.

A binary may need to conform to externally controlled conventions which can include a different naming convention.

GUI applications may wish to choose a more user focused naming convention, like "Title Case" or "Sentence case".

## Example

```toml
[[bin]]
name = "foo_bar"
```

Should be written as:

```toml
[[bin]]
name = "foo-bar"
```

Source: [`lints`](https://doc.rust-lang.org/1.100.1/cargo/reference/lints.html#non_kebab_case_bins).
