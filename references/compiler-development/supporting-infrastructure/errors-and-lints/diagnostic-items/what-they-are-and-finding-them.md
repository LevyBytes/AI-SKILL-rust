# Diagnostic items: purpose, finding them and related issues

## Diagnostic Items

While writing lints, it's common to check for specific types, traits, and functions.
This raises the question on how to check for these.
Types can be checked by their complete type path.
However, this requires hard coding paths and can lead to misclassifications in some edge cases.
To counteract this,
rustc has introduced diagnostic items that are used to identify types via [`Symbol`](https://doc.rust-lang.org/nightly/nightly-rustc/rustc_span/symbol/struct.Symbol.html)s.

## Finding diagnostic items

Diagnostic items are added to items inside `rustc`/`std`/`core`/`alloc` with the
`rustc_diagnostic_item` attribute.
The item for a specific type can be found by
opening the source code in the documentation and looking for this attribute.
Note that it's often added with the `cfg_attr` attribute to avoid compilation errors during tests.
A definition often looks like this:

```rs
// This is the diagnostic item for this type   vvvvvvv
#[cfg_attr(not(test), rustc_diagnostic_item = "Penguin")]
struct Penguin;
```

Diagnostic items are usually only added to traits,
types,
and standalone functions.
If the goal is to check for an associated type or method,
please use the diagnostic item of the item and reference
[*Using Diagnostic Items*](using-diagnostic-items.md).

## Related issues

These are probably only interesting to people who really want to take a deep dive into the topic :)

* [rust#60966](https://github.com/rust-lang/rust/pull/60966): The Rust PR that introduced diagnostic items
* [rust-clippy#5393](https://github.com/rust-lang/rust-clippy/issues/5393): Clippy's tracking issue for moving away from hard coded paths to
  diagnostic item

Source: [`diagnostic-items`](https://github.com/rust-lang/rust/blob/1.100.1/src/doc/rustc-dev-guide/src/diagnostics/diagnostic-items.md).
