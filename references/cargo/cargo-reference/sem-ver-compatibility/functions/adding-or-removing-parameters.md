# Major: adding/removing function parameters

Changing the arity of a function is a breaking change.

```rust,ignore
// MAJOR CHANGE

///////////////////////////////////////////////////////////
// Before
pub fn foo() {}

///////////////////////////////////////////////////////////
// After
pub fn foo(x: i32) {}

///////////////////////////////////////////////////////////
// Example usage that will break.
fn main() {
    updated_crate::foo(); // Error: this function takes 1 argument
}
```

Mitigating strategies:

* Introduce a new function with the new signature and possibly
  [deprecate](../../../../language/attributes/diagnostics/the-deprecated-attribute.md#the-deprecated-attribute) the old one.
* Introduce functions that take a struct argument, where the struct is built
  with the builder pattern. This allows new fields to be added to the struct
  in the future.

Source: [`semver`](https://doc.rust-lang.org/1.100.1/cargo/reference/semver.html#fn-change-arity).
