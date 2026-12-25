# Coercion types: which types coerce to which

r[coerce.types]

r[coerce.types.intro]
Coercion is allowed between the following types:

r[coerce.types.reflexive]

* `T` to `U` if `T` is a [subtype](../subtyping.md) of `U` (*reflexive case*)

r[coerce.types.transitive]

* `T_1` to `T_3` where `T_1` coerces to `T_2` and `T_2` coerces to `T_3` (*transitive case*)

    Note that this is not fully supported yet.

r[coerce.types.mut-reborrow]

* `&mut T` to `&T`

r[coerce.types.mut-pointer]

* `*mut T` to `*const T`

r[coerce.types.ref-to-pointer]

* `&T` to `*const T`

r[coerce.types.mut-to-pointer]

* `&mut T` to `*mut T`

r[coerce.types.deref]

* `&T` or `&mut T` to `&U` if `T` implements `Deref<Target = U>`. For example:

  ```rust
  use std::ops::Deref;

  struct CharContainer {
      value: char,
  }

  impl Deref for CharContainer {
      type Target = char;

      fn deref<'a>(&'a self) -> &'a char {
          &self.value
      }
  }

  fn foo(arg: &char) {}

  fn main() {
      let x = &mut CharContainer { value: 'y' };
      foo(x); //&mut CharContainer is coerced to &char.
  }
  ```

r[coerce.types.deref-mut]

* `&mut T` to `&mut U` if `T` implements `DerefMut<Target = U>`.

r[coerce.types.unsize]

* TyCtor(`T`) to TyCtor(`U`), where TyCtor(`T`) is one of
    - `&T`
    - `&mut T`
    - `*const T`
    - `*mut T`
    - `Box<T>`

    and where `U` can be obtained from `T` by [unsized coercion](unsized-coercions.md#unsized-coercions).

r[coerce.types.fn]

* Function item types to `fn` pointers

r[coerce.types.closure]

* Non capturing closures to `fn` pointers

r[coerce.types.never]

* `!` to any `T`

Source: [`type-coercions`](https://doc.rust-lang.org/1.100.1/reference/type-coercions.html#coercion-types).
