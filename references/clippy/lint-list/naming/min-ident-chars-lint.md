# `clippy::min_ident_chars` (restriction)

Group: `clippy::restriction`. Default level: allow. Added in: 1.72.0.

Message: disallows idents that are too short

## What it does

Checks for identifiers which consist of a single character (or fewer than the configured threshold).

Note: This lint can be very noisy when enabled; it may be desirable to only enable it
temporarily.

## Why restrict this?

To improve readability by requiring that every variable has a name more specific than a single letter can be.

## Example

```rust,ignore
for m in movies {
    let title = m.t;
}
```

Use instead:

```rust,ignore
for movie in movies {
    let title = movie.title;
}
```

## Limitations

Trait implementations which use the same function or parameter name as the trait declaration will
not be warned about, even if the name is below the configured limit.

## Configuration

- [`allowed-idents-below-min-chars`](../../configuration/lint-configuration/naming/short-forbidden-and-non-latin-names.md#allowed-idents-below-min-chars): Allowed names below the minimum allowed characters. The value `".."` can be used as part of the list to indicate that the configured values should be appended to the default configuration of Clippy. By default, any configuration will replace the default value. (default: `["i", "j", "x", "y", "z", "w", "n"]`)
- [`min-ident-chars-lint-trait-impl`](../../configuration/lint-configuration/naming/short-forbidden-and-non-latin-names.md#min-ident-chars-lint-trait-impl): Whether to lint idents that have too few chars even when following trait declaration. (default: `false`)
- [`min-ident-chars-threshold`](../../configuration/lint-configuration/naming/short-forbidden-and-non-latin-names.md#min-ident-chars-threshold): Minimum chars an ident can have, anything below or equal to this will be linted. (default: `1`)

Source: [`min_ident_chars.rs`](https://github.com/rust-lang/rust/blob/1.100.1/src/tools/clippy/clippy_lints/src/min_ident_chars.rs#L16).
