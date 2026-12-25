# Pointer-to-pointer cast: structs with an unsized tail, and generic arguments of trait objects

5. Generics (including lifetimes) and associated types must match exactly.

   > [!EXAMPLE]
   > ```rust,compile_fail,E0606
   > trait Generic<T> {}
   > impl Generic<i32> for () {}
   > impl Generic<u32> for () {}
   >
   > let x = ();
   > let ptr_i32: *const dyn Generic<i32> = &x;
   > // You can't cast to a different generic parameter.
   > let ptr_u32: *const dyn Generic<u32> = ptr_i32 as *const dyn Generic<u32>; // ERROR
   > ```
   >
   > ```rust
   > trait HasType {
   >     type Output;
   > }
   >
   > trait Generic<'x, T> {}
   >
   > fn cast_via_associated<'a, 'b, A, B>(
   >     ptr: *const dyn Generic<'a, A::Output>,
   > ) -> *const dyn Generic<'b, B::Output>
   > where
   >     'a: 'b,
   >     'b: 'a,
   >     A: HasType,
   >     B: HasType<Output = A::Output>, // Forces equality
   > {
   >     ptr as *const dyn Generic<'b, B::Output>
   > }
   > ```

r[expr.as.pointer.unsized.compound]

- When `T` or `U` is a struct or tuple type whose last field is unsized, it has the same metadata and compatibility rules as its last field.

  > [!EXAMPLE]
  > ```rust
  > struct Wrapper(u32, [u8]);
  >
  > let slice: &[u8] = &[1, 2, 3];
  > let ptr: *const [u8] = slice;
  >
  > // The metadata (length 3) is preserved when casting to a struct
  > // where the last field is the unsized type `[u8]`.
  > let wrapper_ptr: *const Wrapper = ptr as *const Wrapper;
  >
  > // And preserved when casting back.
  > let ptr_back: *const [u8] = wrapper_ptr as *const [u8];
  > assert_eq!(ptr_back.len(), 3);
  > ```

Source: [`operator-expr`](https://doc.rust-lang.org/1.100.1/reference/expressions/operator-expr.html#pointer-to-pointer-cast).
