# Attribute `forbid`

Emits an error, preventing the compilation from finishing, when a lint check has failed.

A lint set to `forbid` cannot be overridden by [`allow`](allow-attribute.md) or [`warn`](warn-attribute.md).
Attempting either will result in a compilation error. Writing `#[deny(...)]` on the same lint inside a
`forbid` scope is permitted, but has no effect; the lint remains at the `forbid` level.

This is useful for enforcing strict policies that should not be relaxed
anywhere in the codebase. Example:

```rust
#![forbid(unsafe_code)]

// This would cause a compilation error if uncommented:
// #[allow(unsafe_code)] // error: cannot override `forbid`
```

Multiple lints can be set to `forbid` at once:

```rust
#![forbid(unsafe_code, unused)]
```

[Finding the supported lint checks and their default settings](deny-attribute.md).

For more information, see the Reference on [the `forbid` attribute](../../language/attributes/diagnostics/lint-levels-allow-expect-warn-deny-forbid.md#lint-check-attributes).

Source: [`attribute_docs.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/core/src/attribute_docs.rs#L245).
