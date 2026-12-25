# Traits implemented by `CString`

## Operator traits

```rust
impl Drop for CString
impl Deref for CString
impl Index<RangeFull> for CString
```

## Conversion traits

```rust
impl From<CString> for Vec<u8>
impl Borrow<CStr> for CString
impl<'a> From<Cow<'a, CStr>> for CString
impl From<Box<CStr>> for CString
impl From<Vec<NonZero<u8>>> for CString
impl FromStr for CString
impl TryFrom<CString> for String
impl From<CString> for Box<CStr>
impl<'a> From<CString> for Cow<'a, CStr>
impl<'a> From<&'a CString> for Cow<'a, CStr>
impl From<CString> for Arc<CStr>
impl From<CString> for Rc<CStr>
impl From<&CStr> for CString
impl AsRef<CStr> for CString
```

## Comparison, cloning, hashing and marker traits

```rust
impl StructuralPartialEq for CString
impl PartialEq for CString
impl PartialOrd for CString
impl Eq for CString
impl Ord for CString
impl Hash for CString
impl Clone for CString
impl Default for CString
impl PartialEq<CStr> for CString
impl PartialEq<&CStr> for CString
impl PartialEq<Cow<'_, CStr>> for CString
impl PartialEq<CString> for CStr
impl PartialEq<CString> for Cow<'_, CStr>
```

## Formatting and error traits

```rust
impl Debug for CString
```

Source: [`c_str.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/alloc/src/ffi/c_str.rs#L109).
