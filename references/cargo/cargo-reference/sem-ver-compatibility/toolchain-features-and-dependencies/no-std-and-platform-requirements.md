# Requirements on the environment: switching from `no_std` support to requiring `std`, and changing the platform

## Major: switching from `no_std` support to requiring `std`

If your library specifically supports a [`no_std`](../../../../language/names/preludes/extern-prelude-and-no-std.md#the-no_std-attribute) environment, it is a
breaking change to make a new release that requires `std`.

```rust,ignore,skip
// MAJOR CHANGE

///////////////////////////////////////////////////////////
// Before
#![no_std]
pub fn foo() {}

///////////////////////////////////////////////////////////
// After
pub fn foo() {
    std::time::SystemTime::now();
}

///////////////////////////////////////////////////////////
// Example usage that will break.
// This will fail to link for no_std targets because they don't have a `std` crate.
#![no_std]
use updated_crate::foo;

fn example() {
    foo();
}
```

Mitigation strategies:

* A common idiom to avoid this is to include a `std` [Cargo feature](../../features/defining-features.md) that
  optionally enables `std` support, and when the feature is off, the library
  can be used in a `no_std` environment.

## Possibly-breaking: changing the platform and environment requirements

There is a very wide range of assumptions a library makes about the
environment that it runs in, such as the host platform, operating system
version, available services, filesystem support, etc. It can be a breaking
change if you make a new release that restricts what was previously supported,
for example requiring a newer version of an operating system. These changes
can be difficult to track, since you may not always know if a change breaks in
an environment that is not automatically tested.

Some projects may deem this acceptable breakage, particularly if the breakage
is unlikely for most users, or the project doesn't have the resources to
support all environments. Another notable situation is when a vendor
discontinues support for some hardware or OS, the project may deem it
reasonable to also discontinue support.

Mitigation strategies:

* Document the platforms and environments you specifically support.
* Test your code on a wide range of environments in CI.

Source: [`semver`](https://doc.rust-lang.org/1.100.1/cargo/reference/semver.html#attr-no-std-to-std).
