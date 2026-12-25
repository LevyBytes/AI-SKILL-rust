# Writing a `TypeFoldable` implementation

In almost all cases, we don’t want to replace the whole struct; we only want to replace `ty::Ty`s in
the struct, so usually we call `super_fold_with`.
A typical implementation that `MyFoldable` could have might do something like this:

```rust,ignore
my_foldable: MyFoldable<'tcx>
my_foldable.subst(..., subst)

impl TypeFoldable for MyFoldable {
  fn super_fold_with(&self, folder: &mut impl TypeFolder<'tcx>) -> MyFoldable {
    MyFoldable {
      def_id: self.def_id.fold_with(folder),
      ty: self.ty.fold_with(folder),
    }
  }

  fn super_visit_with(..) { }
}
```

Notice that here,
we implement `super_fold_with` to go over the fields of `MyFoldable` and call `fold_with` on *them*.
That is, a folder may replace `def_id` and `ty`, but not the whole `MyFoldable` struct.

Here is another example to put things together: suppose we have a type like `Vec<Vec<X>>`.
The `ty::Ty` would look like: `Adt(Vec, &[Adt(Vec, &[Param(X)])])`.
If we want to do `subst(X => u32)`,
then we would first look at the overall type.
We would see that there are no substitutions to be made at the outer level,
so we would descend one level and look at `Adt(Vec, &[Param(X)])`.
There are still no substitutions to be made here, so we would descend again.
Now we are looking at `Param(X)`, which can be substituted, so we replace it with `u32`.
We can’t descend any more, so we are done,
and the overall result is `Adt(Vec, &[Adt(Vec, &[u32])])`.

One last thing to mention: often when folding over a `TypeFoldable`,
we don’t want to change most things.
We only want to do something when we reach a type.
That means there may be a lot of
`TypeFoldable` types whose implementations basically just forward to their fields’ `TypeFoldable`
implementations.
Such implementations of `TypeFoldable` tend to be pretty tedious to write by hand.
For this reason, there is a `derive` macro that allows you to `#![derive(TypeFoldable)]`.
It is defined [here](https://github.com/rust-lang/rust/blob/HEAD/compiler/rustc_macros/src/type_foldable.rs).

**`subst`** In the case of substitutions the [actual folder](https://github.com/rust-lang/rust/blob/75ff3110ac6d8a0259023b83fd20d7ab295f8dd6/src/librustc_middle/ty/subst.rs#L440-L451)
is going to be doing the indexing we’ve already mentioned.
There we define a `Folder` and call `fold_with` on the `TypeFoldable` to process yourself.
Then [fold_ty](https://github.com/rust-lang/rust/blob/75ff3110ac6d8a0259023b83fd20d7ab295f8dd6/src/librustc_middle/ty/subst.rs#L512-L536) the method that process each type it looks for a `ty::Param` and for those
it replaces it for something from the list of substitutions, otherwise recursively process the type.
To replace it, calls [ty_for_param](https://github.com/rust-lang/rust/blob/75ff3110ac6d8a0259023b83fd20d7ab295f8dd6/src/librustc_middle/ty/subst.rs#L552-L587)
and all that does is index into the list of substitutions with the index of the `Param`.

Source: [`ty-fold`](https://github.com/rust-lang/rust/blob/1.100.1/src/doc/rustc-dev-guide/src/ty-fold.md).
