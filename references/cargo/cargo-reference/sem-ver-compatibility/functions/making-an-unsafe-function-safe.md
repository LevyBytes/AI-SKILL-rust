# Minor: making an `unsafe` function safe

A previously `unsafe` function can be made safe without breaking code.

Note however that it may cause the [`unused_unsafe`](../../../../compiler/lint-list/unused-code/unused-unsafe-lint.md) lint to
trigger as in the example below, which will cause local crates that have
specified `#![deny(warnings)]` to stop compiling. Per [introducing new
lints](../toolchain-features-and-dependencies/introducing-new-lints.md), it is allowed for updates to introduce new warnings.

Going the other way (making a safe function `unsafe`) is a breaking change.

```rust,ignore
// MINOR CHANGE

///////////////////////////////////////////////////////////
// Before
pub unsafe fn foo() {}

///////////////////////////////////////////////////////////
// After
pub fn foo() {}

///////////////////////////////////////////////////////////
// Example use of the library that will trigger a lint.
use updated_crate::foo;

unsafe fn bar(f: unsafe fn()) {
    f()
}

fn main() {
    unsafe { foo() }; // The `unused_unsafe` lint will trigger here
    unsafe { bar(foo) };
}
```

Making a previously `unsafe` associated function or method on structs / enums
safe is also a minor change, while the same is not true for associated
function on traits (see [any change to trait item signatures](../traits-and-implementations/trait-item-signatures.md)).

Source: [`semver`](https://doc.rust-lang.org/1.100.1/cargo/reference/semver.html#fn-unsafe-safe).
