# Traits implemented by `ManuallyDrop`

## Operator traits

```rust
impl<T: ?Sized> Deref for ManuallyDrop<T>
impl<T: ?Sized> DerefMut for ManuallyDrop<T>
impl<T: ?Sized> DerefPure for ManuallyDrop<T>
```

## Comparison, cloning, hashing and marker traits

```rust
impl<T: Copy + ?Sized> Copy for ManuallyDrop<T>
impl<T: Clone + ?Sized> Clone for ManuallyDrop<T>
impl<T: Default + ?Sized> Default for ManuallyDrop<T>
impl<T: PartialEq + ?Sized> StructuralPartialEq for ManuallyDrop<T>
impl<T: PartialEq + ?Sized> PartialEq for ManuallyDrop<T>
impl<T: Eq + ?Sized> Eq for ManuallyDrop<T>
impl<T: PartialOrd + ?Sized> PartialOrd for ManuallyDrop<T>
impl<T: Ord + ?Sized> Ord for ManuallyDrop<T>
impl<T: Hash + ?Sized> Hash for ManuallyDrop<T>
```

## Formatting and error traits

```rust
impl<T: Debug + ?Sized> Debug for ManuallyDrop<T>
```

## Other traits

```rust
impl<T: CloneFromCell> CloneFromCell for ManuallyDrop<T>
```

Source: [`manually_drop.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/core/src/mem/manually_drop.rs#L156).
