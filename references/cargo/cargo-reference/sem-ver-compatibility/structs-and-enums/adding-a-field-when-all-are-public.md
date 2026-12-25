# Major: adding a private or public field when all current fields are public

## Major: adding a private struct field when all current fields are public

When a private field is added to a struct that previously had all public fields,
this will break any code that attempts to construct it with a [struct literal](../../../../language/statements-and-expressions/expressions/struct-expressions.md).

```rust,ignore
// MAJOR CHANGE

///////////////////////////////////////////////////////////
// Before
pub struct Foo {
    pub f1: i32,
}

///////////////////////////////////////////////////////////
// After
pub struct Foo {
    pub f1: i32,
    f2: i32,
}

///////////////////////////////////////////////////////////
// Example usage that will break.
fn main() {
    let x = updated_crate::Foo { f1: 123 }; // Error: cannot construct `Foo`
}
```

Mitigation strategies:

* Do not add new fields to all-public field structs.
* Mark structs as [`#[non_exhaustive]`](../../../../language/attributes/declaring-non-exhaustive-types.md#the-non_exhaustive-attribute) when first introducing
  a struct to prevent users from using struct literal syntax, and instead
  provide a constructor method and/or [Default](../../../../core/default-trait/default-trait.md) implementation.

## Major: adding a public field when no private field exists

When a public field is added to a struct that has all public fields, this will
break any code that attempts to construct it with a [struct literal](../../../../language/statements-and-expressions/expressions/struct-expressions.md).

```rust,ignore
// MAJOR CHANGE

///////////////////////////////////////////////////////////
// Before
pub struct Foo {
    pub f1: i32,
}

///////////////////////////////////////////////////////////
// After
pub struct Foo {
    pub f1: i32,
    pub f2: i32,
}

///////////////////////////////////////////////////////////
// Example usage that will break.
fn main() {
    let x = updated_crate::Foo { f1: 123 }; // Error: missing field `f2`
}
```

Mitigation strategies:

* Do not add new fields to all-public field structs.
* Mark structs as [`#[non_exhaustive]`](../../../../language/attributes/declaring-non-exhaustive-types.md#the-non_exhaustive-attribute) when first introducing
  a struct to prevent users from using struct literal syntax, and instead
  provide a constructor method and/or [Default](../../../../core/default-trait/default-trait.md) implementation.

Source: [`semver`](https://doc.rust-lang.org/1.100.1/cargo/reference/semver.html#struct-add-private-field-when-public).
