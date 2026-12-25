use std::{slice, mem};

// There are multiple ways to do this, and there are multiple problems
// with the following (transmute) way.
fn split_at_mut_transmute<T>(slice: &mut [T], mid: usize)
                             -> (&mut [T], &mut [T]) {
    let len = slice.len();
    assert!(mid <= len);
    unsafe {
        let slice2 = mem::transmute::<&mut [T], &mut [T]>(slice);
        // first: transmute is not type safe; all it checks is that T and
        // U are of the same size. Second, right here, you have two
        // mutable references pointing to the same memory.
        (&mut slice[0..mid], &mut slice2[mid..len])
    }
}

// This gets rid of the type safety problems; `&mut *` will *only* give
// you a `&mut T` from a `&mut T` or `*mut T`.
fn split_at_mut_casts<T>(slice: &mut [T], mid: usize)
                         -> (&mut [T], &mut [T]) {
    let len = slice.len();
    assert!(mid <= len);
    unsafe {
        let slice2 = &mut *(slice as *mut [T]);
        // however, you still have two mutable references pointing to
        // the same memory.
        (&mut slice[0..mid], &mut slice2[mid..len])
    }
}

// This is how the standard library does it. This is the best method, if
// you need to do something like this
fn split_at_stdlib<T>(to_split: &mut [T], mid: usize)
                      -> (&mut [T], &mut [T]) {
    let len = to_split.len();
    assert!(mid <= len);
    unsafe {
        let ptr = to_split.as_mut_ptr();
        let fst = slice::from_raw_parts_mut(ptr, mid);
        let snd = slice::from_raw_parts_mut(ptr.add(mid), len - mid);
        // The function now has three mutable references to overlapping memory:
        // `to_split`, `fst`, and `snd`.
        // `to_split` is never used after `let ptr = ...` so it can be treated as "dead".
        // This leaves two "live" mutable slice references, `fst` and `snd`, with no overlap.
        (fst, snd)
    }
}
