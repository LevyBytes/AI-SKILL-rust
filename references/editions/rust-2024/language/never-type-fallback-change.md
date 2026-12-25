# Never type fallback change: summary and details

## Summary

> [!NOTE]
> The changes previously documented in this chapter are no longer edition-specific as of Rust 1.100.
>
> Never type (`!`) to any type ("never-to-any") coercions now fall back to never type (`!`) rather than to unit type (`()`) on all editions.
>
> The `dependency_on_unit_never_type_fallback` lint, which handled the migration, has also been removed.
>
> The description of "never-to-any" coercions below is kept for informational purposes.

## Details

When the compiler sees a value of type `!` (never) in a [coercion site](../../../language/type-system/type-coercions/coercion-sites-in-lets-arguments-and-fields.md#coercion-sites), it implicitly inserts a coercion to allow the type checker to infer any type:

```rust,should_panic
// This:
let x: u8 = panic!();

// ...is (essentially) turned by the compiler into:
let x: u8 = absurd(panic!());

// ...where `absurd` is the following function
// (it's sound because `!` always marks unreachable code):
fn absurd<T>(x: !) -> T { x }
```

This can lead to compilation errors if the type cannot be inferred:

```rust,compile_fail,E0282
# fn absurd<T>(x: !) -> T { x }
// This:
{ panic!() };

// ...gets turned into this:
{ absurd(panic!()) }; //~ ERROR can't infer the type of `absurd`
```

To prevent such errors, the compiler remembers where it inserted `absurd` calls, and if it can't infer the type, it uses the fallback type instead:

```rust,should_panic
# fn absurd<T>(x: !) -> T { x }
type Fallback = /* An arbitrarily selected type! */ !;
{ absurd::<Fallback>(panic!()) }
```

This is what is known as "never type fallback".

Historically, the fallback type has been `()` (unit).  This caused `!` to spontaneously coerce to `()` even when the compiler would not infer `()` without the fallback.  That was confusing and has prevented the stabilization of the `!` type.

On all editions, the fallback type is now `!`.  This makes things work more intuitively.  Now when you pass `!` and there is no reason to coerce it to something else, it is kept as `!`.

In some cases your code might depend on the fallback type being `()`, so this can cause compilation errors or changes in behavior.

Source: [`never-type-fallback`](https://doc.rust-lang.org/1.100.1/edition-guide/rust-2024/never-type-fallback.html).
