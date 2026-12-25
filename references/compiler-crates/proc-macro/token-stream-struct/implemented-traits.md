# Traits implemented by `TokenStream`

## Conversion traits

```rust
impl FromStr for TokenStream
impl From<TokenTree> for TokenStream
```

## Comparison, cloning, hashing and marker traits

```rust
impl Clone for TokenStream
impl !Send for TokenStream
impl !Sync for TokenStream
impl Default for TokenStream
```

## Formatting and error traits

```rust
impl Display for TokenStream
impl Debug for TokenStream
```

## Iterator traits

```rust
impl FromIterator<TokenTree> for TokenStream
impl FromIterator<TokenStream> for TokenStream
impl Extend<TokenTree> for TokenStream
impl Extend<TokenStream> for TokenStream
impl Extend<Group> for TokenStream
impl Extend<Literal> for TokenStream
impl Extend<Punct> for TokenStream
impl Extend<Ident> for TokenStream
impl IntoIterator for TokenStream
```

## Other traits

```rust
impl ToTokens for TokenStream
```

Source: [`proc_macro`](https://github.com/rust-lang/rust/blob/1.100.1/library/proc_macro/src/lib.rs#L236).
