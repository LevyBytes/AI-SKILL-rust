# Options about public items: `avoid-breaking-exported-api`, `inherent-impl-lint-scope` and `pub-underscore-fields-behavior`

## `avoid-breaking-exported-api`

Suppress lints whenever the suggested change would cause breakage for other crates.

**Default Value:** `true`

**Affected lints:**

* [`box_collection`](../../lint-list/boxes-and-memory-use/box-collection-lint.md)
* [`enum_variant_names`](../../lint-list/naming/enum-variant-names-lint.md)
* [`large_types_passed_by_value`](../../lint-list/functions-and-closures/large-types-passed-by-value-lint.md)
* [`linkedlist`](../../lint-list/collections-slices-and-ranges/linkedlist-lint.md)
* [`needless_pass_by_ref_mut`](../../lint-list/functions-and-closures/needless-pass-by-ref-mut-lint.md)
* [`option_option`](../../lint-list/option-and-result/option-option-lint.md)
* [`owned_cow`](../../lint-list/clones-moves-and-drops/owned-cow-lint.md)
* [`rc_buffer`](../../lint-list/boxes-and-memory-use/rc-buffer-lint.md)
* [`rc_mutex`](../../lint-list/concurrency-and-async/rc-mutex-lint.md)
* [`redundant_allocation`](../../lint-list/boxes-and-memory-use/redundant-allocation-lint.md)
* [`ref_option`](../../lint-list/option-and-result/ref-option-lint.md)
* [`single_call_fn`](../../lint-list/functions-and-closures/single-call-fn-lint.md)
* [`trivially_copy_pass_by_ref`](../../lint-list/functions-and-closures/trivially-copy-pass-by-ref-lint.md)
* [`unnecessary_box_returns`](../../lint-list/boxes-and-memory-use/unnecessary-box-returns-lint.md)
* [`unnecessary_wraps`](../../lint-list/option-and-result/unnecessary-wraps-lint.md)
* [`unused_self`](../../lint-list/functions-and-closures/unused-self-lint.md)
* [`upper_case_acronyms`](../../lint-list/naming/upper-case-acronyms-lint.md)
* [`vec_box`](../../lint-list/boxes-and-memory-use/vec-box-lint.md)
* [`wrong_self_convention`](../../lint-list/functions-and-closures/wrong-self-convention-lint.md)

## `inherent-impl-lint-scope`

Sets the scope ("crate", "file", or "module") in which duplicate inherent `impl` blocks for the same type are linted.

**Default Value:** `"crate"`

**Affected lints:**

* [`multiple_inherent_impl`](../../lint-list/structs-and-enums/multiple-inherent-impl-lint.md)

## `pub-underscore-fields-behavior`

Lint "public" fields in a struct that are prefixed with an underscore based on their
exported visibility, or whether they are marked as "pub".

**Default Value:** `"PubliclyExported"`

**Affected lints:**

* [`pub_underscore_fields`](../../lint-list/structs-and-enums/pub-underscore-fields-lint.md)

Source: [`lint_configuration`](https://doc.rust-lang.org/1.100.1/clippy/lint_configuration.html#avoid-breaking-exported-api).
