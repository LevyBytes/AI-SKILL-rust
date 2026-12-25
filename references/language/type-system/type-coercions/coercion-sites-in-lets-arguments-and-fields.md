# Type coercions: coercion sites in `let` statements, arguments and literals

## Type coercions

r[coerce]

r[coerce.intro]
**Type coercions** are implicit operations that change the type of a value. They happen automatically at specific locations and are highly restricted in what types actually coerce.

r[coerce.as]
Any conversions allowed by coercion can also be explicitly performed by the [type cast operator](../../statements-and-expressions/expressions/operator-expressions/casts/type-cast-expressions.md), `as`.

Coercions are originally defined in [RFC 401](https://github.com/rust-lang/rfcs/blob/master/text/0401-coercions.md) and expanded upon in [RFC 1558](https://github.com/rust-lang/rfcs/blob/master/text/1558-closure-to-fn-coercion.md).

## Coercion sites

r[coerce.site]

r[coerce.site.intro]
A coercion can only occur at certain coercion sites in a program; these are typically places where the desired type is explicit or can be derived by propagation from explicit types (without type inference). Possible coercion sites are:

r[coerce.site.let]

* `let` statements where an explicit type is given.

   For example, `&mut 42` is coerced to have type `&i8` in the following:

   ```rust
   let _: &i8 = &mut 42;
   ```

r[coerce.site.value]

* `static` and `const` item declarations (similar to `let` statements).

r[coerce.site.argument]

* Arguments for function calls

  The value being coerced is the actual parameter, and it is coerced to the type of the formal parameter.

  For example, `&mut 42` is coerced to have type `&i8` in the following:

  ```rust
  fn bar(_: &i8) { }

  fn main() {
      bar(&mut 42);
  }
  ```

  For method calls, the receiver (`self` parameter) type is coerced differently, see the documentation on [method-call expressions](../../statements-and-expressions/expressions/method-call-expressions.md) for details.

r[coerce.site.constructor]

* Instantiations of struct, union, or enum variant fields

  For example, `&mut 42` is coerced to have type `&i8` in the following:

  ```rust
  struct Foo<'a> { x: &'a i8 }

  fn main() {
      Foo { x: &mut 42 };
  }
  ```

Source: [`type-coercions`](https://doc.rust-lang.org/1.100.1/reference/type-coercions.html).
