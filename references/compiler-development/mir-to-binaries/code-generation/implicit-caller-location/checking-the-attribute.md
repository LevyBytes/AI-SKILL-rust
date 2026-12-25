# `#[track_caller]`: checking the attribute and traits

The `#[track_caller]` attribute is checked alongside other codegen attributes to ensure the
function:

* has the `"Rust"` ABI (as opposed to e.g., `"C"`)
* is not a closure
* is not `#[naked]`

If the use is valid, we set [`CodegenFnAttrsFlags::TRACK_CALLER`](https://doc.rust-lang.org/nightly/nightly-rustc/rustc_middle/middle/codegen_fn_attrs/struct.CodegenFnAttrFlags.html#associatedconstant.TRACK_CALLER).
This flag influences the return value of
[`InstanceKind::requires_caller_location`](https://doc.rust-lang.org/nightly/nightly-rustc/rustc_middle/ty/instance/enum.InstanceKind.html#method.requires_caller_location) which is in turn
used in both const and codegen contexts to ensure correct propagation.

## Traits

When applied to trait method implementations, the attribute works as it does for regular functions.

When applied to a trait method prototype,
the attribute applies to all implementations of the method.
When applied to a default trait method implementation, the attribute takes effect on
that implementation *and* any overrides.

Examples:

The full example is in [checking-the-attribute-example.rs](../../../../../assets/compiler-development/checking-the-attribute-example.rs), 55 lines.

Source: [`implicit-caller-location`](https://github.com/rust-lang/rust/blob/1.100.1/src/doc/rustc-dev-guide/src/backend/implicit-caller-location.md#the-attribute).
