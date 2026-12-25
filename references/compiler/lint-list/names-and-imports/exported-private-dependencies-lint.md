# `exported_private_dependencies` lint (warn by default)

The `exported_private_dependencies` lint detects private dependencies
that are exposed in a public interface.

## Example

```rust,ignore (needs-dependency)
pub fn foo() -> Option<some_private_dependency::Thing> {
    None
}
```

This will produce:

```text
warning: type `bar::Thing` from private dependency 'bar' in public interface
 --> src/lib.rs:3:1
  |
3 | pub fn foo() -> Option<bar::Thing> {
  | ^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
  |
  = note: `#[warn(exported_private_dependencies)]` on by default
```

## Explanation

Dependencies can be marked as "private" to indicate that they are not
exposed in the public interface of a crate. This can be used by Cargo
to independently resolve those dependencies because it can assume it
does not need to unify them with other packages using that same
dependency. This lint is an indication of a violation of that
contract.

To fix this, avoid exposing the dependency in your public interface.
Or, switch the dependency to a public dependency.

Note that support for this is only available on the nightly channel.
See [RFC 1977](https://rust-lang.github.io/rfcs/1977-public-private-dependencies.html) for more details, as well as the [Cargo documentation](../../../cargo/cargo-reference/unstable-features/dependencies-and-features/public-dependency.md).

Source: [`warn-by-default`](https://doc.rust-lang.org/1.100.1/rustc/lints/listing/warn-by-default.html#exported-private-dependencies).
