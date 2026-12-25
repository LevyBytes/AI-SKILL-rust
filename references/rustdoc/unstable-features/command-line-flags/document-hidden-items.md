# `--document-hidden-items`

## `--document-hidden-items`: Show items that are `#[doc(hidden)]`

By default, `rustdoc` does not document items that are annotated with
[`#[doc(hidden)]`](../../how-to-write-documentation/the-doc-attribute/hidden.md).

`--document-hidden-items` causes all items to be documented as if they did not have `#[doc(hidden)]`, except that hidden items will be shown with a 👻 icon.

Here is a table that fully describes which items are documented with each combination of `--document-hidden-items` and `--document-private-items`:

| rustdoc flags                   | items that will be documented         |
|---------------------------------|---------------------------------------|
| neither flag                    | only public items that are not hidden |
| only `--document-hidden-items`  | all public items                      |
| only `--document-private-items` | all items that are not hidden         |
| both flags                      | all items                             |

Source: [`unstable-features`](https://doc.rust-lang.org/1.100.1/rustdoc/unstable-features.html#--document-hidden-items-show-items-that-are-dochidden).
