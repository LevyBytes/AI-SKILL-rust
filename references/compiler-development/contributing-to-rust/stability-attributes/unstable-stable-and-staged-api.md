# Stability attributes: `unstable`, `stable` and `staged_api`

## Stability attributes

This section is about the stability attributes and schemes that allow stable
APIs to use unstable APIs internally in the rustc standard library.

**NOTE**: this section is for *library* features, not *language* features.
For instructions on stabilizing a language feature,
see [Stabilizing Features](../stabilizing-language-features/before-the-stabilization-pr.md).

## unstable

The `#[unstable(feature = "foo", issue = "1234", reason = "lorem ipsum")]`
attribute explicitly marks an item as unstable.
Items that are marked as
"unstable" cannot be used without a corresponding `#![feature]` attribute on
the crate, even on a nightly compiler.
This restriction only applies across
crate boundaries, unstable items may be used within the crate that defines them.

The `issue` field specifies the associated GitHub [issue number](https://github.com/rust-lang/rust/issues).
This field is required,
and all unstable features should have an associated tracking issue.
In rare cases where there is no sensible value, `issue = "none"` is used.

The `unstable` attribute infects all sub-items, where the attribute doesn't
have to be reapplied.
So, if you apply this to a module, all items in the module will be unstable.

If you rename a feature, you can add `old_name = "old_name"` to produce a
useful error message.

You can make specific sub-items stable by using the `#[stable]` attribute on
them.
The stability scheme works similarly to how `pub` works.
You can have public functions of non-public modules,
and you can have stable functions in unstable modules or vice versa.

Previously, due to a [rustc bug](https://github.com/rust-lang/rust/issues/15702), stable items inside unstable modules were
available to stable code in that location.
As of  September 2024, items with [accidentally stabilized
paths](https://github.com/rust-lang/rust/issues/113387) are marked with the `#[rustc_allowed_through_unstable_modules]` attribute
to prevent code dependent on those paths from breaking.
Do *not* add this attribute to any more items,
unless that is needed to avoid breaking changes.

The `unstable` attribute may also have the `soft` value, which makes it a
future-incompatible deny-by-default lint instead of a hard error.
This is used
by the `bench` attribute which was accidentally accepted in the past.
This prevents breaking dependencies by leveraging Cargo's lint capping.

## stable

The `#[stable(feature = "foo", since = "1.420.69")]` attribute explicitly
marks an item as stabilized.
Note that stable functions may use unstable things in their body.

## staged_api

Any crate that uses the `stable` or `unstable` attributes must include the
`#![feature(staged_api)]` attribute on the crate.

Source: [`stability`](https://github.com/rust-lang/rust/blob/1.100.1/src/doc/rustc-dev-guide/src/stability.md).
