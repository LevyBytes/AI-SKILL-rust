# Item options: `source-item-ordering`, `module-item-order-groupings`, the trait order options and `recursive-self-in-type-definitions`

## `source-item-ordering`

Which kind of elements should be ordered internally, possible values being `enum`, `impl`, `module`, `struct`, `trait`.

**Default Value:** `["enum", "impl", "module", "struct", "trait"]`

**Affected lints:**

* [`arbitrary_source_item_ordering`](../../../lint-list/imports-modules-and-visibility/arbitrary-source-item-ordering-lint.md)

## `module-item-order-groupings`

The named groupings of different source item kinds within modules.

**Default Value:** `[["modules", ["extern_crate", "mod", "foreign_mod"]], ["use", ["use"]], ["macros", ["macro"]], ["global_asm", ["global_asm"]], ["UPPER_SNAKE_CASE", ["static", "const"]], ["PascalCase", ["ty_alias", "enum", "struct", "union", "trait", "trait_alias", "impl", "test_binder_constraints"]], ["lower_snake_case", ["fn"]]]`

**Affected lints:**

* [`arbitrary_source_item_ordering`](../../../lint-list/imports-modules-and-visibility/arbitrary-source-item-ordering-lint.md)

## `module-items-ordered-within-groupings`

Whether the items within module groups should be ordered alphabetically or not.

This option can be configured to "all", "none", or a list of specific grouping names that should be checked
(e.g. only "enums").

**Default Value:** `"none"`

**Affected lints:**

* [`arbitrary_source_item_ordering`](../../../lint-list/imports-modules-and-visibility/arbitrary-source-item-ordering-lint.md)

## `trait-assoc-item-kinds-order`

The order of associated items in traits.

**Default Value:** `["const", "type", "fn"]`

**Affected lints:**

* [`arbitrary_source_item_ordering`](../../../lint-list/imports-modules-and-visibility/arbitrary-source-item-ordering-lint.md)

## `trait-impl-item-order`

The required ordering of associated items in trait impls: purely alphabetical,
following the trait definition order, or accepting either.

Note that the trait definition order may change between versions of the
crate defining the trait without being considered a breaking change.

Examples:
When using trait definition item ordering:

```toml
trait-impl-item-order = "trait_item_ordering"
```

When using trait definition item ordering and alphabetical for fallbacks:

```toml
trait-impl-item-order = "alphabetical_or_trait_item_ordering"
```

**Default Value:** `"alphabetical"`

**Affected lints:**

* [`arbitrary_source_item_ordering`](../../../lint-list/imports-modules-and-visibility/arbitrary-source-item-ordering-lint.md)

## `recursive-self-in-type-definitions`

Whether the type itself in a struct or enum should be replaced with `Self` when encountering recursive types.

**Default Value:** `true`

**Affected lints:**

* [`use_self`](../../../lint-list/structs-and-enums/use-self-lint.md)

Source: [`lint_configuration`](https://doc.rust-lang.org/1.100.1/clippy/lint_configuration.html#source-item-ordering).
