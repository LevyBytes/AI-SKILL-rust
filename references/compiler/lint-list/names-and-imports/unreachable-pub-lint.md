# `unreachable_pub` lint (allowed by default)

The `unreachable_pub` lint triggers for `pub` items not reachable from other crates - that
means neither directly accessible, nor reexported (with `pub use`), nor leaked through
things like return types (which the [`unnameable_types`](unnameable-types-lint.md) lint can detect if desired).

## Example

```rust,compile_fail
#![deny(unreachable_pub)]
mod foo {
    pub mod bar {

    }
}
```

This will produce:

```text
error: unreachable `pub` item
 --> lint_example.rs:4:5
  |
4 |     pub mod bar {
  |     ---^^^^^^^^
  |     |
  |     help: consider restricting its visibility: `pub(crate)`
  |
  = help: or consider exporting it for use by other crates
note: the lint level is defined here
 --> lint_example.rs:1:9
  |
1 | #![deny(unreachable_pub)]
  |         ^^^^^^^^^^^^^^^
```

## Explanation

The `pub` keyword both expresses an intent for an item to be publicly available, and also
signals to the compiler to make the item publicly accessible. The intent can only be
satisfied, however, if all items which contain this item are *also* publicly accessible.
Thus, this lint serves to identify situations where the intent does not match the reality.

If you wish the item to be accessible elsewhere within the crate, but not outside it, the
`pub(crate)` visibility is recommended to be used instead. This more clearly expresses the
intent that the item is only visible within its own crate.

This lint is "allow" by default because it will trigger for a large amount of existing Rust code.
Eventually it is desired for this to become warn-by-default.

Source: [`allowed-by-default`](https://doc.rust-lang.org/1.100.1/rustc/lints/listing/allowed-by-default.html#unreachable-pub).
