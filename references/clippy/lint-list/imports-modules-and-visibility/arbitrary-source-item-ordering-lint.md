# `clippy::arbitrary_source_item_ordering` (restriction)

Group: `clippy::restriction`. Default level: allow. Added in: 1.84.0.

Message: arbitrary source item ordering

## What it does

Confirms that items are sorted in source files as per configuration.

## Why restrict this?

Keeping a consistent ordering throughout the codebase helps with working
as a team, and possibly improves maintainability of the codebase. The
idea is that by defining a consistent and enforceable rule for how
source files are structured, less time will be wasted during reviews on
a topic that is (under most circumstances) not relevant to the logic
implemented in the code. Sometimes this will be referred to as
"bikeshedding".

The content of items with a representation clause attribute, such as
`#[repr(C)]` will not be checked, as the order of their fields or
variants might be dictated by an external API (application binary
interface).

## Default Ordering and Configuration

As there is no generally applicable rule, and each project may have
different requirements, the lint can be configured with high
granularity. The configuration is split into two stages:

1. Which item kinds that should have an internal order enforced.
2. Individual ordering rules per item kind.

The item kinds that can be linted are:

- Module (with customized groupings, alphabetical within - configurable)
- Trait (with customized order of associated items, alphabetical within)
- Enum, Impl, Struct (purely alphabetical)

### Module Item Order

Due to the large variation of items within modules, the ordering can be
configured on a very granular level. Item kinds can be grouped together
arbitrarily, items within groups will be ordered alphabetically. The
following table shows the default groupings:

| Group              | Item Kinds           |
|--------------------|----------------------|
| `modules`          | "mod", "foreign_mod" |
| `use`              | "use"                |
| `macros`           | "macro"              |
| `global_asm`       | "global_asm"         |
| `UPPER_SNAKE_CASE` | "static", "const"    |
| `PascalCase`       | "ty_alias", "opaque_ty", "enum", "struct", "union", "trait", "trait_alias", "impl" |
| `lower_snake_case` | "fn"                 |

The groups' names are arbitrary and can be changed to suit the
conventions that should be enforced for a specific project.

All item kinds must be accounted for to create an enforceable linting
rule set. Following are some example configurations that may be useful.

Example: *module inclusions and use statements to be at the top*

```toml
module-item-order-groupings = [
    [ "modules", [ "extern_crate", "mod", "foreign_mod" ], ],
    [ "use", [ "use", ], ],
    [ "everything_else", [ "macro", "global_asm", "static", "const", "ty_alias", "enum", "struct", "union", "trait", "trait_alias", "impl", "fn", ], ],
]
```

Example: *only consts and statics should be alphabetically ordered*

It is also possible to configure a selection of module item groups that
should be ordered alphabetically. This may be useful if for example
statics and consts should be ordered, but the rest should be left open.

```toml
module-items-ordered-within-groupings = ["UPPER_SNAKE_CASE"]
```

Source: [`arbitrary_source_item_ordering.rs`](https://github.com/rust-lang/rust/blob/1.100.1/src/tools/clippy/clippy_lints/src/arbitrary_source_item_ordering.rs#L19).
