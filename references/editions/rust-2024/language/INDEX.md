# Rust 2024: language changes

The following chapters detail changes to the language in the 2024 Edition.

- Open when a lock in the condition of `if let` is released before `else`, or the lint `if_let_rescope` fires. [`if let` temporary scope](if-let-temporary-scope.md).
- Open when `if let Some(x) = a && x > 1` is refused in an older edition. [`let` chains in `if` and `while`](let-chains-in-if-and-while.md).
- Open when a borrow in the last expression of a block no longer compiles, or starts to compile. [Tail expression temporary scope](tail-expression-temporary-scope.md).
- Open when the lint `rust_2024_incompatible_pat` rewrites a pattern to a fully explicit one. [Match ergonomics reservations: summary and migration](match-ergonomics-reservations.md).
- Open when `mut`, `ref` or `&` inside a pattern on a reference is an error, and the reason is needed. [Match ergonomics reservations: details of the restrictions](match-ergonomics-restrictions-in-detail.md).
- Open when `extern "C" { ... }` without `unsafe` is an error, or items in it should be marked `safe`. [Unsafe `extern` blocks](unsafe-extern-blocks.md).
- Open when the compiler asks for `#[unsafe(...)]` around one of these attributes. [Unsafe attributes: `no_mangle`, `export_name` and `link_section`](unsafe-attributes.md).
- Open when calling an unsafe operation inside an `unsafe fn` gives a warning, and the body needs its own `unsafe` block. [`unsafe_op_in_unsafe_fn` warning](unsafe-op-in-unsafe-fn-warning.md).
- Open when an uninferred type becomes `!` instead of `()`, and why this applies to all editions now. [Never type fallback change: summary and details](never-type-fallback-change.md).
- Open when `f()?;` or a panicking closure fails to compile after an upgrade and needs an explicit type. [Never type fallback change: migration](never-type-fallback-fixing-code.md).
- Open when a macro matches `const` blocks or `_` with a different rule than before. [Macro Fragment Specifiers: `expr` and `expr_2021`](macro-fragment-specifiers.md).
- Open when a `macro_rules` rule with a bare `$name` is an error although it is never used. [Missing macro fragment specifiers](missing-macro-fragment-specifiers.md).
- Open when a function or variable is called `gen` and needs `r#gen`. [`gen` keyword](gen-keyword.md).
- Open when macro input with several `#` characters in a row no longer tokenizes. [Reserved syntax: `#"text"#` and `##`](reserved-syntax.md).

## RPIT lifetime capture rules

- Open when a function that returns `impl Trait` now borrows from all its arguments. [RPIT lifetime capture rules: summary, capturing and edition-specific rules when no `use<..>` bound is present](rpit-lifetime-capture-rules.md).
- Open when a captured parameter comes from an `impl` block, a `for<'a>` or an anonymous argument type. [RPIT capture: outer generic parameters, lifetimes from higher-ranked binders and argument position impl Trait (APIT)](rpit-parameters-in-scope.md).
- Open when the lint `impl_trait_overcaptures` asks for a `use<..>` bound, or cannot add it because a type has no name. [Migrating while avoiding overcapturing, and migrating cases involving APIT](rpit-migration-and-overcapturing.md).
- Open when old code uses a helper trait or `+ 'a` to mention a hidden lifetime in `impl Trait`. [Migrating away from the `Captures` trick and the outlives trick](rpit-replacing-captures-and-outlives-tricks.md).

## Disallow references to static mut

- Open when borrowing a mutable global, also implicitly through a method or `println!`, is refused. [Disallow references to `static mut`: the `static_mut_refs` lint](disallow-references-to-static-mut.md).
- Open when replacing a mutable global with a safe type that can be shared. [Alternatives to `static mut`: don't use globals, atomics, Mutex or RwLock](static-mut-replaced-by-atomics-and-locks.md).
- Open when a global is written once at startup and read afterwards. [Alternatives to `static mut`: OnceLock or LazyLock, and `no_std` one-time initialization](static-mut-replaced-by-one-time-initialization.md).
- Open when a global is passed to a C library or used with interrupts disabled, and the code itself must uphold the safety rules. [Alternatives to `static mut`: raw pointers, `UnsafeCell` with `Sync` and safe references](static-mut-with-raw-pointers-and-unsafe-cell.md).
- Open when filtering these pages by name or keyword. [Topic catalog](topics.json).

Source: [`language`](https://doc.rust-lang.org/1.100.1/edition-guide/rust-2024/language.html).
