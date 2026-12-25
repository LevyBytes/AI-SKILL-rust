# `Request`: `provide_ref` and `provide_ref_with`

## `provide_ref`

```rust
pub fn provide_ref<T: ?Sized + 'static>(&mut self, value: &'a T) -> &mut Self
```

`impl<'a> Request<'a>`. Nightly-only: `error_generic_member_access`.

Provides a reference. The referee type must be bounded by `'static`,
but may be unsized.

### Examples

Provides a reference to a field as a `&str`.

```rust
#![feature(error_generic_member_access)]

use core::error::Request;

#[derive(Debug)]
struct SomeConcreteType { field: String }

impl std::fmt::Display for SomeConcreteType {
    fn fmt(&self, f: &mut std::fmt::Formatter<'_>) -> std::fmt::Result {
        write!(f, "{} failed", self.field)
    }
}

impl std::error::Error for SomeConcreteType {
    fn provide<'a>(&'a self, request: &mut Request<'a>) {
        request.provide_ref::<str>(&self.field);
    }
}
```

## `provide_ref_with`

```rust
pub fn provide_ref_with<T: ?Sized + 'static>(
    &mut self,
    fulfil: impl FnOnce() -> &'a T,
) -> &mut Self
```

`impl<'a> Request<'a>`. Nightly-only: `error_generic_member_access`.

Provides a reference computed using a closure. The referee type
must be bounded by `'static`, but may be unsized.

### Examples

Provides a reference to a field as a `&str`.

```rust
#![feature(error_generic_member_access)]

use core::error::Request;

#[derive(Debug)]
struct SomeConcreteType { business: String, party: String }
fn today_is_a_weekday() -> bool { true }

impl std::fmt::Display for SomeConcreteType {
    fn fmt(&self, f: &mut std::fmt::Formatter<'_>) -> std::fmt::Result {
        write!(f, "{} failed", self.business)
    }
}

impl std::error::Error for SomeConcreteType {
    fn provide<'a>(&'a self, request: &mut Request<'a>) {
        request.provide_ref_with::<str>(|| {
            if today_is_a_weekday() {
                &self.business
            } else {
                &self.party
            }
        });
    }
}
```

Source: [`error.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/core/src/error.rs#L687).
