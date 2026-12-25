# Using diagnostic items: `is_diagnostic_item` and `get_diagnostic_item`

In rustc, diagnostic items are looked up via [`Symbol`](https://doc.rust-lang.org/nightly/nightly-rustc/rustc_span/symbol/struct.Symbol.html)s from inside the
[`rustc_span::symbol::sym`](https://doc.rust-lang.org/nightly/nightly-rustc/rustc_span/symbol/sym/index.html) module.
These can then be mapped to [`DefId`](https://doc.rust-lang.org/nightly/nightly-rustc/rustc_hir/def_id/struct.DefId.html)s
using [`TyCtxt::get_diagnostic_item()`](https://doc.rust-lang.org/nightly/nightly-rustc/rustc_middle/ty/context/struct.TyCtxt.html#method.get_diagnostic_item) or checked if they match a [`DefId`](https://doc.rust-lang.org/nightly/nightly-rustc/rustc_hir/def_id/struct.DefId.html)
using [`TyCtxt::is_diagnostic_item()`](https://doc.rust-lang.org/nightly/nightly-rustc/rustc_middle/ty/context/struct.TyCtxt.html#method.is_diagnostic_item).
When mapping from a diagnostic item to a [`DefId`](https://doc.rust-lang.org/nightly/nightly-rustc/rustc_hir/def_id/struct.DefId.html), the method will return a `Option<DefId>`.
This can be `None` if either the symbol isn't a diagnostic item or the type is not registered, for
instance when compiling with `#[no_std]`.
All the following examples are based on [`DefId`](https://doc.rust-lang.org/nightly/nightly-rustc/rustc_hir/def_id/struct.DefId.html)s and their usage.

## Example: Checking for a type

```rust
use rustc_span::symbol::sym;

/// This example checks if the given type (`ty`) has the type `HashMap` using
/// `TyCtxt::is_diagnostic_item()`
fn example_1(cx: &LateContext<'_>, ty: Ty<'_>) -> bool {
    match ty.kind() {
        ty::Adt(adt, _) => cx.tcx.is_diagnostic_item(sym::HashMap, adt.did()),
        _ => false,
    }
}
```

## Example: Checking for a trait implementation

```rust
/// This example checks if a given [`DefId`] from a method is part of a trait
/// implementation defined by a diagnostic item.
fn is_diag_trait_item(
    cx: &LateContext<'_>,
    def_id: DefId,
    diag_item: Symbol
) -> bool {
    if let Some(trait_did) = cx.tcx.trait_of_item(def_id) {
        return cx.tcx.is_diagnostic_item(diag_item, trait_did);
    }
    false
}
```

## Associated Types

Associated types of diagnostic items can be accessed indirectly by first
getting the [`DefId`](https://doc.rust-lang.org/nightly/nightly-rustc/rustc_hir/def_id/struct.DefId.html) of the trait and then calling [`TyCtxt::associated_items()`](https://doc.rust-lang.org/nightly/nightly-rustc/rustc_middle/ty/context/struct.TyCtxt.html#method.associated_items).
This returns an [`AssocItems`](https://doc.rust-lang.org/nightly/nightly-rustc/rustc_middle/ty/assoc/struct.AssocItems.html) object which can be used for further checks.
Checkout [`clippy_utils::ty::get_iterator_item_ty()`](https://github.com/rust-lang/rust-clippy/blob/305177342fbc622c0b3cb148467bab4b9524c934/clippy_utils/src/ty.rs#L55-L72) for an example usage of this.

## Usage in Clippy

Clippy tries to use diagnostic items where possible and has developed some
wrapper and utility functions.
Please also refer to its documentation when using diagnostic items in Clippy.
(See [*Common tools for writing lints*](../../../../clippy/development/common-tools/overview-and-compiler-guide-links.md).)

Source: [`diagnostic-items`](https://github.com/rust-lang/rust/blob/1.100.1/src/doc/rustc-dev-guide/src/diagnostics/diagnostic-items.md#using-diagnostic-items).
