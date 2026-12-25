# Pointer-to-pointer cast: between trait objects

1. The principal trait must be the same.

   > [!EXAMPLE]
   > ```rust,compile_fail,E0606
   > trait Foo {}
   > trait Bar {}
   > impl Foo for i32 {}
   > impl Bar for i32 {}
   >
   > let x: i32 = 42;
   > let ptr_foo: *const dyn Foo = &x as *const dyn Foo;
   > // You can't cast to a different principal trait.
   > let ptr_bar: *const dyn Bar = ptr_foo as *const dyn Bar; // ERROR
   > ```


2. Auto traits may be removed.

   > [!EXAMPLE]
   > ```rust
   > trait Foo {}
   > struct S;
   > impl Foo for S {}
   > unsafe impl Send for S {}
   >
   > let s = S;
   > let ptr_send: *const (dyn Foo + Send) = &s;
   > // Removing an auto trait.
   > let ptr_no_send: *const dyn Foo = ptr_send as *const dyn Foo;
   > ```


3. Auto traits may be added only if they are a super trait of the principal trait.

   > [!EXAMPLE]
   > ```rust
   > trait Foo: Send {}
   > struct S;
   > impl Foo for S {}
   > unsafe impl Send for S {}
   >
   > let s = S;
   > let ptr_no_send: *const dyn Foo = &s;
   > // Adding an auto trait.
   > let ptr_send: *const (dyn Foo + Send) = ptr_no_send as *const (dyn Foo + Send);
   > ```
   >
   > ```rust,compile_fail,E0804
   > trait Foo {}
   > # struct S;
   > # impl Foo for S {}
   > # unsafe impl Send for S {}
   > #
   > # let s = S;
   > # let ptr_no_send: *const dyn Foo = &s;
   > // Same as above, except trait Foo does not have Send as a super trait.
   > let ptr_send: *const (dyn Foo + Send) = ptr_no_send as *const (dyn Foo + Send); // ERROR
   > ```


4. Trailing lifetimes may only be shortened.

   > [!EXAMPLE]
   > ```rust
   > trait Foo {}
   >
   > fn shorten_lifetime<'long: 'short, 'short>(
   >     ptr: *const (dyn Foo + 'long),
   > ) -> *const (dyn Foo + 'short) {
   >     // Shortening the lifetime is allowed.
   >     ptr as *const (dyn Foo + 'short)
   > }
   > ```
   >
   > ```rust,compile_fail
   > trait Foo {}
   >
   > fn lengthen_lifetime<'long: 'short, 'short>(
   >     ptr: *const (dyn Foo + 'short),
   > ) -> *const (dyn Foo + 'long) {
   >     // It is not allowed to cast to a longer lifetime.
   >     ptr as *const (dyn Foo + 'long) // ERROR
   > }
   > ```

Source: [`operator-expr`](https://doc.rust-lang.org/1.100.1/reference/expressions/operator-expr.html#pointer-to-pointer-cast).
