# `unnameable_test_items` lint (warn by default)

The `unnameable_test_items` lint detects [`#[test]`](../../../language/attributes/testing/the-test-attribute.md#the-test-attribute) functions
that are not able to be run by the test harness because they are in a
position where they are not nameable.

## Example

```rust,test
fn main() {
    #[test]
    fn foo() {
        // This test will not fail because it does not run.
        assert_eq!(1, 2);
    }
}
```

This will produce:

```text
warning: cannot test inner items
 --> lint_example.rs:2:5
  |
2 |     #[test]
  |     ^^^^^^^
  |
  = note: `#[warn(unnameable_test_items)]` on by default
```

## Explanation

In order for the test harness to run a test, the test function must be
located in a position where it can be accessed from the crate root.
This generally means it must be defined in a module, and not anywhere
else such as inside another function. The compiler previously allowed
this without an error, so a lint was added as an alert that a test is
not being used. Whether or not this should be allowed has not yet been
decided, see [RFC 2471](https://github.com/rust-lang/rfcs/pull/2471#issuecomment-397414443) and [issue #36629](https://github.com/rust-lang/rust/issues/36629).

Source: [`warn-by-default`](https://doc.rust-lang.org/1.100.1/rustc/lints/listing/warn-by-default.html#unnameable-test-items).
