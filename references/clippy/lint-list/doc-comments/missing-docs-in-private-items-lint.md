# `clippy::missing_docs_in_private_items` (restriction)

Group: `clippy::restriction`. Default level: allow. Added in: pre 1.29.0.

Message: detects missing documentation for private members

## What it does

Warns if there is missing documentation for any private documentable item.

## Why restrict this?

Doc is good. *rustc* has a `MISSING_DOCS`
allowed-by-default lint for
public members, but has no way to enforce documentation of private items.
This lint fixes that.

## Configuration

- [`missing-docs-allow-unused`](../../configuration/lint-configuration/documentation-and-comments/missing-documentation-checks.md#missing-docs-allow-unused): Whether to allow fields starting with an underscore to skip documentation requirements (default: `false`)
- [`missing-docs-in-crate-items`](../../configuration/lint-configuration/documentation-and-comments/missing-documentation-checks.md#missing-docs-in-crate-items): Whether to **only** check for missing documentation in items visible within the current crate. For example, `pub(crate)` items. (default: `false`)

Source: [`missing_doc.rs`](https://github.com/rust-lang/rust/blob/1.100.1/src/tools/clippy/clippy_lints/src/missing_doc.rs#L14).
