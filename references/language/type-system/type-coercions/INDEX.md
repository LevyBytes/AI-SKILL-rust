# Type coercions

- Open when a value changes its type without `as`, and asking at which places that happens. [Type coercions: coercion sites in `let` statements, arguments and literals](coercion-sites-in-lets-arguments-and-fields.md).
- Open when a returned value, array element, tuple or block tail is converted implicitly. [Coercion sites: function results, assignments and nested expressions](coercion-sites-in-results-and-nested-expressions.md).
- Open when checking whether `&mut T` to `&T`, a reference through `Deref` or a closure to `fn` is automatic. [Coercion types: which types coerce to which](coercion-types.md).
- Open when `[T; N]` becomes `[T]`, or a concrete type becomes `dyn Trait` behind a pointer. [Unsized coercions](unsized-coercions.md).
- Open when `if` branches, `match` arms or array elements have different types that must be unified. [Least upper bound coercions](least-upper-bound-coercions.md).
- Open when filtering these pages by name or keyword. [Topic catalog](topics.json).
