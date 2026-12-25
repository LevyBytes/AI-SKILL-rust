# `clippy::arbitrary_source_item_ordering`: known problems, an ordered trait and its options

## Known Problems

### Performance Impact

Keep in mind, that ordering source code alphabetically can lead to
reduced performance in cases where the most commonly used enum variant
isn't the first entry anymore, and similar optimizations that can reduce
branch misses, cache locality and such. Either don't use this lint if
that's relevant, or disable the lint in modules or items specifically
where it matters. Other solutions can be to use profile guided
optimization (PGO), post-link optimization (e.g. using BOLT for LLVM),
or other advanced optimization methods. A good starting point to dig
into optimization is [cargo-pgo](https://github.com/Kobzol/cargo-pgo/blob/main/README.md).

### Lints on a Contains basis

The lint can be disabled only on a "contains" basis, but not per element
within a "container", e.g. the lint works per-module, per-struct,
per-enum, etc. but not for "don't order this particular enum variant".

### Module documentation

Module level rustdoc comments are not part of the resulting syntax tree
and as such cannot be linted from within `check_mod`. Instead, the
`rustdoc::missing_documentation` lint may be used.

### Module Tests

This lint does not implement detection of module tests (or other feature
dependent elements for that matter). To lint the location of mod tests,
the lint `items_after_test_module` can be used instead.

## Example

```rust,no_run
trait TraitUnordered {
    const A: bool;
    const C: bool;
    const B: bool;

    type SomeType;

    fn a();
    fn c();
    fn b();
}
```

Use instead:

```rust,no_run
trait TraitOrdered {
    const A: bool;
    const B: bool;
    const C: bool;

    type SomeType;

    fn a();
    fn b();
    fn c();
}
```

## Configuration

- [`module-item-order-groupings`](../../configuration/lint-configuration/code-style/item-order-and-self-in-type-definitions.md#module-item-order-groupings): The named groupings of different source item kinds within modules. (default: `[["modules", ["extern_crate", "mod", "foreign_mod"]], ["use", ["use"]], ["macros", ["macro"]], ["global_asm", ["global_asm"]], ["UPPER_SNAKE_CASE", ["static", "const"]], ["PascalCase", ["ty_alias", "enum", "struct", "union", "trait", "trait_alias", "impl", "test_binder_constraints"]], ["lower_snake_case", ["fn"]]]`)
- [`module-items-ordered-within-groupings`](../../configuration/lint-configuration/code-style/item-order-and-self-in-type-definitions.md#module-items-ordered-within-groupings): Whether the items within module groups should be ordered alphabetically or not. (default: `"none"`)
- [`source-item-ordering`](../../configuration/lint-configuration/code-style/item-order-and-self-in-type-definitions.md#source-item-ordering): Which kind of elements should be ordered internally, possible values being `enum`, `impl`, `module`, `struct`, `trait`. (default: `["enum", "impl", "module", "struct", "trait"]`)
- [`trait-assoc-item-kinds-order`](../../configuration/lint-configuration/code-style/item-order-and-self-in-type-definitions.md#trait-assoc-item-kinds-order): The order of associated items in traits. (default: `["const", "type", "fn"]`)
- [`trait-impl-item-order`](../../configuration/lint-configuration/code-style/item-order-and-self-in-type-definitions.md#trait-impl-item-order): The required ordering of associated items in trait impls: purely alphabetical, following the trait definition order, or accepting either. (default: `"alphabetical"`)

Source: [`arbitrary_source_item_ordering.rs`](https://github.com/rust-lang/rust/blob/1.100.1/src/tools/clippy/clippy_lints/src/arbitrary_source_item_ordering.rs#L19).
