# Before defining a lint: its type and its name

## Define New Lints

The first step in the journey of a new lint is the definition
and registration of the lint in Clippy's codebase.
We can use the Clippy dev tools to handle this step since setting up the
lint involves some boilerplate code.

## Lint types

A lint type is the category of items and expressions in which your lint focuses on.

As of the writing of this documentation update, there are 11 _types_ of lints
besides the numerous standalone lints living under `clippy_lints/src/`:

- `cargo`
- `casts`
- `functions`
- `loops`
- `matches`
- `methods`
- `misc_early`
- `operators`
- `transmute`
- `types`
- `unit_types`

These types group together lints that share some common behaviors. For instance,
`functions` groups together lints that deal with some aspects of functions in
Rust, like definitions, signatures and attributes.

For more information, feel free to compare the lint files under any category
with [All Clippy lints](https://rust-lang.github.io/rust-clippy/master/) or ask one of the maintainers.

## Lint name

A good lint name is important, make sure to check the [lint naming
guidelines](https://rust-lang.github.io/rfcs/0344-conventions-galore.html#lints). Don't worry, if the lint name doesn't fit, a Clippy
team member will alert you in the PR process.

We'll name our example lint that detects functions named "foo" `foo_functions`.
Check the [lint naming guidelines](https://rust-lang.github.io/rfcs/0344-conventions-galore.html#lints) to see why this name makes
sense.

Source: [`defining_lints`](https://doc.rust-lang.org/1.100.1/clippy/development/defining_lints.html).
