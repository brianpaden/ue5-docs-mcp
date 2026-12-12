# TArray: Arrays in Unreal Engine

> Source: https://dev.epicgames.com/documentation/en-us/unreal-engine/array-containers-in-unreal-engine

> Application Version: 5.8

The simplest container class in Unreal Engine is `TArray`. `TArray` is responsible for the ownership and organization of a sequence of other objects (called "elements") of the same type. As a `TArray` is a sequence, its elements have a well-defined order and its functions are used to deterministically manipulate those objects and their order.

## TArray

`TArray` is the most common container class within Unreal Engine. It is fast, memory efficient, and safe. `TArray` types are defined by two properties: Element type, and an optional allocator.

The element type is the type of the objects that will be stored in the array. `TArray` is what is called a homogenous container, meaning that all of its elements are strictly the same type; you cannot store elements of different types in a single `TArray`.

The allocator is quite frequently omitted and will default to one which is appropriate for most use cases. It defines how the objects are laid out in memory and how the array should grow to accommodate more elements. There are a number of different allocators you can use if you decide that the default behavior is not for you, or you can write your own. More on this later.

`TArray` is a value type, meaning that it should be treated similarly as any other built-in type, like `int32` or `float`. It is not designed to be extended, and creating or destroying `TArray` instances with `new` and `delete` is not a recommended practice. The elements are also value types, and the array owns them. Destruction of a `TArray` will result in the destruction of any elements it still contains. Creating a TArray variable from another will copy its elements into the new variable; there is no shared state.

## Creating and Filling an Array

To create an array, define it like this:

```json
{
  "type": "code_snippet",
  "description": "",
  "snippet_type": "cpp_programming",
  "title": "",
  "code_preview": "TArray&lt;int32&gt; IntArray;",
  "lines_of_code": 1,
  "id": 97972,
  "url_signature": "eyJzbmlwcGV0X2lkIjo5Nzk3MiwidXJsX2V4cGlyZXNfYXQiOiIyMDI2LTEyLTA2VDAyOjMzOjU4KzAwOjAwIn0=--c48f607dc837977bb7f9cd5d869945aa6ef7e5929a219854131aa742a4090227",
  "settings": {
    "is_hidden": false
  }
}
```

This creates an empty array designed to hold a sequence of integers. The element type can be any value type that is copyable and destructible according to normal C++ value rules, like `int32`, `FString`, `TSharedPtr`, and so on. No allocator has been specified, so the `TArray` will use the default, heap-based allocator. At this point, no memory has been allocated.

```json
{
  "type": "callout",
  "callout_type": "warning",
  "blocks": [
    {
      "type": "paragraph",
      "content": "<code class=\"inline-code\">TArray</code> (like many Unreal Engine containers) assumes that the element type is trivially relocatable, meaning that elements can safely be moved from one location in memory to another by directly copying raw bytes.",
      "settings": {
        "is_hidden": false
      }
    }
  ],
  "settings": {
    "is_hidden": false
  }
}
```

`TArrays` can be populated in several ways. One way is with the `Init` function, which will fill an array with a number of copies of an element:

```json
{
  "type": "code_snippet",
  "description": "",
  "snippet_type": "cpp_programming",
  "title": "",
  "code_preview": "IntArray.Init(10, 5);\n\t// IntArray == [10,10,10,10,10]",
  "lines_of_code": 2,
  "id": 97973,
  "url_signature": "eyJzbmlwcGV0X2lkIjo5Nzk3MywidXJsX2V4cGlyZXNfYXQiOiIyMDI2LTEyLTA2VDAyOjMzOjU4KzAwOjAwIn0=--2bef1a6b8562c8b45d87db426a655b07a14d908038ac942c5f49c229e3d7f5cd",
  "settings": {
    "is_hidden": false
  }
}
```

`Add` and `Emplace` functions can create new elements at the end of the array:

```json
{
  "type": "code_snippet",
  "description": "",
  "snippet_type": "cpp_programming",
  "title": "",
  "code_preview": "TArray&lt;FString&gt; StrArr;\n\tStrArr.Add    (TEXT(&quot;Hello&quot;));\n\tStrArr.Emplace(TEXT(&quot;World&quot;));\n\t// StrArr == [&quot;Hello&quot;,&quot;World&quot;]",
  "lines_of_code": 4,
  "id": 97974,
  "url_signature": "eyJzbmlwcGV0X2lkIjo5Nzk3NCwidXJsX2V4cGlyZXNfYXQiOiIyMDI2LTEyLTA2VDAyOjMzOjU4KzAwOjAwIn0=--11e8ffb9eda2a06d56ae741b00e9ab6e375b60b08c8b335f5e08a34ac9a81507",
  "settings": {
    "is_hidden": false
  }
}
```

The array's allocator provides memory as needed when new elements are added to the array. The default allocator adds enough memory for multiple new elements whenever the current array size is exceeded. `Add` and `Emplace` do much the same thing but with a subtle difference:

- `Add` (or `Push`) will copy (or move) an instance of the element type into the array.
- `Emplace` will use the arguments you give it to construct a new instance of the element type.

In the case of our `TArray<FString>`, `Add` will create a temporary `FString` from the string literal and then move the contents of that temporary `FString` into a new `FString` inside the container, whereas `Emplace` will just create the new `FString` directly using the string literal. The end result is the same, but `Emplace` avoids creating a temporary variable, which is often undesirable for non-trivial value types like `FString`.

In general, `Emplace` is preferable to `Add`, in that it avoids creating unnecessary temporary variables at the call site which are then copied or moved into the container. As a rule of thumb, use `Add` for trivial types and `Emplace` otherwise. `Emplace` will never be less efficient than `Add`, but `Add` may read better.

`Append` adds multiple elements at once from either another `TArray`, or a pointer to a regular C array and the size of that array:

```json
{
  "type": "code_snippet",
  "description": "",
  "snippet_type": "cpp_programming",
  "title": "",
  "code_preview": "FString Arr[] = { TEXT(&quot;of&quot;), TEXT(&quot;Tomorrow&quot;) };\n\tStrArr.Append(Arr, ARRAY_COUNT(Arr));\n\t// StrArr == [&quot;Hello&quot;,&quot;World&quot;,&quot;of&quot;,&quot;Tomorrow&quot;]",
  "lines_of_code": 3,
  "id": 97975,
  "url_signature": "eyJzbmlwcGV0X2lkIjo5Nzk3NSwidXJsX2V4cGlyZXNfYXQiOiIyMDI2LTEyLTA2VDAyOjMzOjU4KzAwOjAwIn0=--be7bd833d1dbf428af38c15105d5fc9d84256f0e06124707985d7bcd198ebda1",
  "settings": {
    "is_hidden": false
  }
}
```

`AddUnique` only adds a new element to the container if an equivalent element doesn't already exist. Equivalence is checked by using the element type's `operator==`:

```json
{
  "type": "code_snippet",
  "description": "",
  "snippet_type": "cpp_programming",
  "title": "",
  "code_preview": "StrArr.AddUnique(TEXT(&quot;!&quot;));\n\t// StrArr == [&quot;Hello&quot;,&quot;World&quot;,&quot;of&quot;,&quot;Tomorrow&quot;,&quot;!&quot;]\n\n\tStrArr.AddUnique(TEXT(&quot;!&quot;));\n\t// StrArr is unchanged as &quot;!&quot; is already an element",
  "lines_of_code": 5,
  "id": 97976,
  "url_signature": "eyJzbmlwcGV0X2lkIjo5Nzk3NiwidXJsX2V4cGlyZXNfYXQiOiIyMDI2LTEyLTA2VDAyOjMzOjU4KzAwOjAwIn0=--f72a3b855d78e270f5bf458d5564049c19d4d8837681b76c24f6a41f892d2e8d",
  "settings": {
    "is_hidden": false
  }
}
```

`Insert`, like `Add`, `Emplace` and `Append`, adds a single element or a copy of an array of elements at a given index:

```json
{
  "type": "code_snippet",
  "description": "",
  "snippet_type": "cpp_programming",
  "title": "",
  "code_preview": "StrArr.Insert(TEXT(&quot;Brave&quot;), 1);\n\t// StrArr == [&quot;Hello&quot;,&quot;Brave&quot;,&quot;World&quot;,&quot;of&quot;,&quot;Tomorrow&quot;,&quot;!&quot;]",
  "lines_of_code": 2,
  "id": 97977,
  "url_signature": "eyJzbmlwcGV0X2lkIjo5Nzk3NywidXJsX2V4cGlyZXNfYXQiOiIyMDI2LTEyLTA2VDAyOjMzOjU4KzAwOjAwIn0=--924731e9a1977ebe6c3790c257c0de07a11f7c9716a198a1868af7010174d40e",
  "settings": {
    "is_hidden": false
  }
}
```

The `SetNum` function can directly set the number of array elements, with new elements being created using the element type's default constructor if the new number is greater than the current one:

```json
{
  "type": "code_snippet",
  "description": "",
  "snippet_type": "cpp_programming",
  "title": "",
  "code_preview": "StrArr.SetNum(8);\n\t// StrArr == [&quot;Hello&quot;,&quot;Brave&quot;,&quot;World&quot;,&quot;of&quot;,&quot;Tomorrow&quot;,&quot;!&quot;,&quot;&quot;,&quot;&quot;]",
  "lines_of_code": 2,
  "id": 97978,
  "url_signature": "eyJzbmlwcGV0X2lkIjo5Nzk3OCwidXJsX2V4cGlyZXNfYXQiOiIyMDI2LTEyLTA2VDAyOjMzOjU4KzAwOjAwIn0=--6e5d3f51cfeb1f8a9d23ac7ba1e104228dfd2b646ceefcb98931397e629b7b20",
  "settings": {
    "is_hidden": false
  }
}
```

`SetNum` will also remove elements if the new number is less than the current one. More detailed information on element removal will come later:

```json
{
  "type": "code_snippet",
  "description": "",
  "snippet_type": "cpp_programming",
  "title": "",
  "code_preview": "StrArr.SetNum(6);\n\t// StrArr == [&quot;Hello&quot;,&quot;Brave&quot;,&quot;World&quot;,&quot;of&quot;,&quot;Tomorrow&quot;,&quot;!&quot;]",
  "lines_of_code": 2,
  "id": 97979,
  "url_signature": "eyJzbmlwcGV0X2lkIjo5Nzk3OSwidXJsX2V4cGlyZXNfYXQiOiIyMDI2LTEyLTA2VDAyOjMzOjU4KzAwOjAwIn0=--f0dba388f85aa91b2013337c2258e34b128ccd0f42405a3a640b078c2681fc55",
  "settings": {
    "is_hidden": false
  }
}
```

## Iteration

There are several ways to iterate over the elements of your array, but the recommended way is to use the C++ ranged-for feature:

```json
{
  "type": "code_snippet",
  "description": "",
  "snippet_type": "cpp_programming",
  "title": "",
  "code_preview": "FString JoinedStr;\n\tfor (auto&amp; Str : StrArr)\n\t{\n\t\tJoinedStr += Str;\n\t\tJoinedStr += TEXT(&quot; &quot;);\n\t}\n\t// JoinedStr == &quot;Hello Brave World of Tomorrow ! &quot;",
  "lines_of_code": 7,
  "id": 97980,
  "url_signature": "eyJzbmlwcGV0X2lkIjo5Nzk4MCwidXJsX2V4cGlyZXNfYXQiOiIyMDI2LTEyLTA2VDAyOjMzOjU4KzAwOjAwIn0=--40a793492391ce1ac3e9c026ff37165320b1a5e818758aa5cc033c48910882f0",
  "settings": {
    "is_hidden": false
  }
}
```

Regular index-based iteration is also possible, of course:

```json
{
  "type": "code_snippet",
  "description": "",
  "snippet_type": "cpp_programming",
  "title": "",
  "code_preview": "for (int32 Index = 0; Index != StrArr.Num(); ++Index)\n\t{\n\t\tJoinedStr += StrArr[Index];\n\t\tJoinedStr += TEXT(&quot; &quot;);\n\t}",
  "lines_of_code": 5,
  "id": 97981,
  "url_signature": "eyJzbmlwcGV0X2lkIjo5Nzk4MSwidXJsX2V4cGlyZXNfYXQiOiIyMDI2LTEyLTA2VDAyOjMzOjU4KzAwOjAwIn0=--31bad1026ee051012b4ef2ab16c3ad7ad745597e07658091ebe1504902d2699f",
  "settings": {
    "is_hidden": false
  }
}
```

Finally, arrays also have their own iterator type for more control over your iteration. There are two functions called `CreateIterator` and `CreateConstIterator` which can be used for read-write or read-only access to the elements respectively:

```json
{
  "type": "code_snippet",
  "description": "",
  "snippet_type": "cpp_programming",
  "title": "",
  "code_preview": "for (auto It = StrArr.CreateConstIterator(); It; ++It)\n\t{\n\t\tJoinedStr += *It;\n\t\tJoinedStr += TEXT(&quot; &quot;);\n\t}",
  "lines_of_code": 5,
  "id": 97982,
  "url_signature": "eyJzbmlwcGV0X2lkIjo5Nzk4MiwidXJsX2V4cGlyZXNfYXQiOiIyMDI2LTEyLTA2VDAyOjMzOjU4KzAwOjAwIn0=--b02e69233c54ab2ff9f53a8d33f868fa6e29f7984e0dda29db15b467b3bb0dd4",
  "settings": {
    "is_hidden": false
  }
}
```

## Sorting

Arrays can be sorted simply by calling the `Sort` function:

```json
{
  "type": "code_snippet",
  "description": "",
  "snippet_type": "cpp_programming",
  "title": "",
  "code_preview": "StrArr.Sort();\n\t// StrArr == [&quot;!&quot;,&quot;Brave&quot;,&quot;Hello&quot;,&quot;of&quot;,&quot;Tomorrow&quot;,&quot;World&quot;]",
  "lines_of_code": 2,
  "id": 97983,
  "url_signature": "eyJzbmlwcGV0X2lkIjo5Nzk4MywidXJsX2V4cGlyZXNfYXQiOiIyMDI2LTEyLTA2VDAyOjMzOjU4KzAwOjAwIn0=--392c5e72b448d2c321e07743d488c890170a175ed60de8dec091686a0cc45c42",
  "settings": {
    "is_hidden": false
  }
}
```

Here, the values are sorted by means of the element type's `operator<`. In FString's case, this is a case-insensitive lexicographical comparison. A binary predicate can also be implemented to provide different ordering semantics, like this:

```json
{
  "type": "code_snippet",
  "description": "",
  "snippet_type": "cpp_programming",
  "title": "",
  "code_preview": "StrArr.Sort([](const FString&amp; A, const FString&amp; B) {\n\t\treturn A.Len() &lt; B.Len();\n\t});\n\t// StrArr == [&quot;!&quot;,&quot;of&quot;,&quot;Hello&quot;,&quot;Brave&quot;,&quot;World&quot;,&quot;Tomorrow&quot;]",
  "lines_of_code": 4,
  "id": 97984,
  "url_signature": "eyJzbmlwcGV0X2lkIjo5Nzk4NCwidXJsX2V4cGlyZXNfYXQiOiIyMDI2LTEyLTA2VDAyOjMzOjU4KzAwOjAwIn0=--bf53f0b1b2147fc71f588b60968297b3e5597db14717c3313536906a0873b470",
  "settings": {
    "is_hidden": false
  }
}
```

Now the strings are sorted by their lengths. Note how the three strings with the same length - "Hello", "Brave" and "World" - have changed order relative to their positions in the array beforehand. This is because `Sort` is unstable and the relative order of equivalent elements (those strings are equivalent here because the predicate only compares length) is not guaranteed. `Sort` is implemented as a quicksort.

The `HeapSort` function, with or without a binary predicate, can be used to perform a heap sort. Whether or not you choose to use it depends on your particular data and how efficiently it sorts compared to the Sort function. Like `Sort`, `HeapSort` is not stable. If we had used `HeapSort` instead of `Sort` above, this would be the result (the same, in this case):

```json
{
  "type": "code_snippet",
  "description": "",
  "snippet_type": "cpp_programming",
  "title": "",
  "code_preview": "StrArr.HeapSort([](const FString&amp; A, const FString&amp; B) {\n\t\treturn A.Len() &lt; B.Len();\n\t});\n\t// StrArr == [&quot;!&quot;,&quot;of&quot;,&quot;Hello&quot;,&quot;Brave&quot;,&quot;World&quot;,&quot;Tomorrow&quot;]",
  "lines_of_code": 4,
  "id": 97985,
  "url_signature": "eyJzbmlwcGV0X2lkIjo5Nzk4NSwidXJsX2V4cGlyZXNfYXQiOiIyMDI2LTEyLTA2VDAyOjMzOjU4KzAwOjAwIn0=--5fa98fad7975670bbc1f7b616955dae50990abf9c8f6f2b3101f68a5cc423516",
  "settings": {
    "is_hidden": false
  }
}
```

Finally, `StableSort` can be used to guarantee the relative order of equivalent elements after sorting. If we had called `StableSort` instead of `Sort` or `HeapSort` above, the result would have been as follows:

```json
{
  "type": "code_snippet",
  "description": "",
  "snippet_type": "cpp_programming",
  "title": "",
  "code_preview": "StrArr.StableSort([](const FString&amp; A, const FString&amp; B) {\n\t\treturn A.Len() &lt; B.Len();\n\t});\n\t// StrArr == [&quot;!&quot;,&quot;of&quot;,&quot;Brave&quot;,&quot;Hello&quot;,&quot;World&quot;,&quot;Tomorrow&quot;]",
  "lines_of_code": 4,
  "id": 97986,
  "url_signature": "eyJzbmlwcGV0X2lkIjo5Nzk4NiwidXJsX2V4cGlyZXNfYXQiOiIyMDI2LTEyLTA2VDAyOjMzOjU4KzAwOjAwIn0=--bd2cd4457a2e6eb8ed42efa7852d935bff82b5968d68e722196773e8f8a92a0d",
  "settings": {
    "is_hidden": false
  }
}
```

That is, "Brave", "Hello" and "World" remain in their same relative order after previously having been lexicographically sorted. `StableSort` is implemented as a merge sort.

## Queries

We can ask the array how many elements it holds by using the `Num` function:

```json
{
  "type": "code_snippet",
  "description": "",
  "snippet_type": "cpp_programming",
  "title": "",
  "code_preview": "int32 Count = StrArr.Num();\n\t// Count == 6",
  "lines_of_code": 2,
  "id": 97987,
  "url_signature": "eyJzbmlwcGV0X2lkIjo5Nzk4NywidXJsX2V4cGlyZXNfYXQiOiIyMDI2LTEyLTA2VDAyOjMzOjU4KzAwOjAwIn0=--0b852517b2eb7b1aef9272769b3e7b4a7ce697bec0d04bda6845bf8bc299c189",
  "settings": {
    "is_hidden": false
  }
}
```

If you need direct access to the array memory, perhaps for interoperability with a C-style API, you can use the `GetData` function to return a pointer to the elements in the array. This pointer is only valid as long as the array exists and before any mutating operations are made to the array. Only the first `Num` indices from the `StrPtr` are dereferenceable:

```json
{
  "type": "code_snippet",
  "description": "",
  "snippet_type": "cpp_programming",
  "title": "",
  "code_preview": "FString* StrPtr = StrArr.GetData();\n\t// StrPtr[0] == &quot;!&quot;\n\t// StrPtr[1] == &quot;of&quot;\n\t// ...\n\t// StrPtr[5] == &quot;Tomorrow&quot;\n\t// StrPtr[6] - undefined behavior",
  "lines_of_code": 6,
  "id": 97988,
  "url_signature": "eyJzbmlwcGV0X2lkIjo5Nzk4OCwidXJsX2V4cGlyZXNfYXQiOiIyMDI2LTEyLTA2VDAyOjMzOjU4KzAwOjAwIn0=--cbc17bc7ce1ba32bf68730f6d4176309768b1a02083ee30c60ec7ef5d221c2d7",
  "settings": {
    "is_hidden": false
  }
}
```

If the container is const, then the returned pointer will also be const.

You can also ask the container how big the elements are:

```json
{
  "type": "code_snippet",
  "description": "",
  "snippet_type": "cpp_programming",
  "title": "",
  "code_preview": "uint32 ElementSize = StrArr.GetTypeSize();\n\t// ElementSize == sizeof(FString)",
  "lines_of_code": 2,
  "id": 97989,
  "url_signature": "eyJzbmlwcGV0X2lkIjo5Nzk4OSwidXJsX2V4cGlyZXNfYXQiOiIyMDI2LTEyLTA2VDAyOjMzOjU4KzAwOjAwIn0=--f26a3ff5e3674dcc747a5288460f5d03833538c2161108846e8a79ab7ffebd7b",
  "settings": {
    "is_hidden": false
  }
}
```

To retrieve elements, you can use the indexing `operator[]` and pass it a zero-based index to the element you want:

```json
{
  "type": "code_snippet",
  "description": "",
  "snippet_type": "cpp_programming",
  "title": "",
  "code_preview": "FString Elem1 = StrArr[1];\n\t// Elem1 == &quot;of&quot;",
  "lines_of_code": 2,
  "id": 97990,
  "url_signature": "eyJzbmlwcGV0X2lkIjo5Nzk5MCwidXJsX2V4cGlyZXNfYXQiOiIyMDI2LTEyLTA2VDAyOjMzOjU4KzAwOjAwIn0=--75484c7db93e42187f4b4747ff254c79116e1e80f56fbcc3e9cb738a25017bca",
  "settings": {
    "is_hidden": false
  }
}
```

Passing an invalid index — less than 0 or greater than or equal to Num() — will cause a runtime error. You can ask the container if a particular index is valid using the `IsValidIndex` function:

```json
{
  "type": "code_snippet",
  "description": "",
  "snippet_type": "cpp_programming",
  "title": "",
  "code_preview": "bool bValidM1 = StrArr.IsValidIndex(-1);\n\tbool bValid0  = StrArr.IsValidIndex(0);\n\tbool bValid5  = StrArr.IsValidIndex(5);\n\tbool bValid6  = StrArr.IsValidIndex(6);\n\t// bValidM1 == false\n\t// bValid0  == true\n\t// bValid5  == true\n\t// bValid6  == false",
  "lines_of_code": 8,
  "id": 97991,
  "url_signature": "eyJzbmlwcGV0X2lkIjo5Nzk5MSwidXJsX2V4cGlyZXNfYXQiOiIyMDI2LTEyLTA2VDAyOjMzOjU4KzAwOjAwIn0=--f44c9f2b9ce43b9a694ada597c45e4d1ed2dbcfb05fc3c2f71f9f1c8627c028c",
  "settings": {
    "is_hidden": false
  }
}
```

`operator[]` returns a reference, so it can also be used to mutate the elements inside the array, assuming your array isn't const:

```json
{
  "type": "code_snippet",
  "description": "",
  "snippet_type": "cpp_programming",
  "title": "",
  "code_preview": "StrArr[3] = StrArr[3].ToUpper();\n\t// StrArr == [&quot;!&quot;,&quot;of&quot;,&quot;Brave&quot;,&quot;HELLO&quot;,&quot;World&quot;,&quot;Tomorrow&quot;]",
  "lines_of_code": 2,
  "id": 97992,
  "url_signature": "eyJzbmlwcGV0X2lkIjo5Nzk5MiwidXJsX2V4cGlyZXNfYXQiOiIyMDI2LTEyLTA2VDAyOjMzOjU4KzAwOjAwIn0=--3bf91ff590fc12b48f6698a17115626237c6d6aad456fdcb2fde0fad332085be",
  "settings": {
    "is_hidden": false
  }
}
```

Like the GetData function, `operator[]` will return a const reference if the array is const. You can also index from the end of the array backward by using the `Last` function. The index defaults to zero. The `Top` function is a synonym for `Last`, except it doesn't take an index:

```json
{
  "type": "code_snippet",
  "description": "",
  "snippet_type": "cpp_programming",
  "title": "",
  "code_preview": "FString ElemEnd  = StrArr.Last();\n\tFString ElemEnd0 = StrArr.Last(0);\n\tFString ElemEnd1 = StrArr.Last(1);\n\tFString ElemTop  = StrArr.Top();\n\t// ElemEnd  == &quot;Tomorrow&quot;\n\t// ElemEnd0 == &quot;Tomorrow&quot;\n\t// ElemEnd1 == &quot;World&quot;\n\t// ElemTop  == &quot;Tomorrow&quot;",
  "lines_of_code": 8,
  "id": 97993,
  "url_signature": "eyJzbmlwcGV0X2lkIjo5Nzk5MywidXJsX2V4cGlyZXNfYXQiOiIyMDI2LTEyLTA2VDAyOjMzOjU4KzAwOjAwIn0=--05587d5e70d9c894785bc53a377d7e191405595b4e779424eee62e1105c33360",
  "settings": {
    "is_hidden": false
  }
}
```

We can ask the array if it contains a certain element:

```json
{
  "type": "code_snippet",
  "description": "",
  "snippet_type": "cpp_programming",
  "title": "",
  "code_preview": "bool bHello   = StrArr.Contains(TEXT(&quot;Hello&quot;));\n\tbool bGoodbye = StrArr.Contains(TEXT(&quot;Goodbye&quot;));\n\t// bHello   == true\n\t// bGoodbye == false",
  "lines_of_code": 4,
  "id": 97994,
  "url_signature": "eyJzbmlwcGV0X2lkIjo5Nzk5NCwidXJsX2V4cGlyZXNfYXQiOiIyMDI2LTEyLTA2VDAyOjMzOjU4KzAwOjAwIn0=--14ab55d00f724215fc9c3efbf8149f1bc9208828525b5c76ae23e628f9b5ff39",
  "settings": {
    "is_hidden": false
  }
}
```

Or ask the array if it contains an element which matches a specific predicate:

```json
{
  "type": "code_snippet",
  "description": "",
  "snippet_type": "cpp_programming",
  "title": "",
  "code_preview": "bool bLen5 = StrArr.ContainsByPredicate([](const FString&amp; Str){\n\t\treturn Str.Len() == 5;\n\t});\n\tbool bLen6 = StrArr.ContainsByPredicate([](const FString&amp; Str){\n\t\treturn Str.Len() == 6;\n\t});\n\t// bLen5 == true\n\t// bLen6 == false",
  "lines_of_code": 8,
  "id": 97995,
  "url_signature": "eyJzbmlwcGV0X2lkIjo5Nzk5NSwidXJsX2V4cGlyZXNfYXQiOiIyMDI2LTEyLTA2VDAyOjMzOjU4KzAwOjAwIn0=--1f84141aec7c8926a693acde72726cf2c5e8e4ffd0eee81bcf2d7e23e916e57f",
  "settings": {
    "is_hidden": false
  }
}
```

We can find elements by using the `Find` family of functions. To check if an element exists and return its index, we use Find:

```json
{
  "type": "code_snippet",
  "description": "",
  "snippet_type": "cpp_programming",
  "title": "",
  "code_preview": "int32 Index;\n\tif (StrArr.Find(TEXT(&quot;Hello&quot;), Index))\n\t{\n\t\t// Index == 3\n\t}",
  "lines_of_code": 5,
  "id": 97996,
  "url_signature": "eyJzbmlwcGV0X2lkIjo5Nzk5NiwidXJsX2V4cGlyZXNfYXQiOiIyMDI2LTEyLTA2VDAyOjMzOjU4KzAwOjAwIn0=--43b1b459dd2671a3656878ec69fe99a355e142060fe5ea2e99dbfea54d2f2cbd",
  "settings": {
    "is_hidden": false
  }
}
```

This sets `Index` to be the index of the first element found. If there are duplicate elements and we instead want to find the index of last element, we use the `FindLast` function instead:

```json
{
  "type": "code_snippet",
  "description": "",
  "snippet_type": "cpp_programming",
  "title": "",
  "code_preview": "int32 IndexLast;\n\tif (StrArr.FindLast(TEXT(&quot;Hello&quot;), IndexLast))\n\t{\n\t\t// IndexLast == 3, because there aren&#39;t any duplicates\n\t}",
  "lines_of_code": 5,
  "id": 97997,
  "url_signature": "eyJzbmlwcGV0X2lkIjo5Nzk5NywidXJsX2V4cGlyZXNfYXQiOiIyMDI2LTEyLTA2VDAyOjMzOjU4KzAwOjAwIn0=--e5e1257de1a0b9d6927b0f9b8d1dce62d7ada5145a486efe512ce3151b973a4d",
  "settings": {
    "is_hidden": false
  }
}
```

Both of these functions return a bool to indicate whether or not an element was found, while also writing the index of that element into a variable when it was found.

`Find` and `FindLast` can also return an element index directly. They will do this if you do not pass the index as an explicit argument. This can be more succinct than the above function, and which function you use depends on what suits your particular need or style.

If no element was found, the special `INDEX_NONE` value is returned:

```json
{
  "type": "code_snippet",
  "description": "",
  "snippet_type": "cpp_programming",
  "title": "",
  "code_preview": "int32 Index2     = StrArr.Find(TEXT(&quot;Hello&quot;));\n\tint32 IndexLast2 = StrArr.FindLast(TEXT(&quot;Hello&quot;));\n\tint32 IndexNone  = StrArr.Find(TEXT(&quot;None&quot;));\n\t// Index2     == 3\n\t// IndexLast2 == 3\n\t// IndexNone  == INDEX_NONE",
  "lines_of_code": 6,
  "id": 97998,
  "url_signature": "eyJzbmlwcGV0X2lkIjo5Nzk5OCwidXJsX2V4cGlyZXNfYXQiOiIyMDI2LTEyLTA2VDAyOjMzOjU4KzAwOjAwIn0=--2b837ebfcea2b83a4ac16b54efd35ff77781a9b7656eecd84a7288aa1f5d899e",
  "settings": {
    "is_hidden": false
  }
}
```

`IndexOfByKey` works similarly, but allows comparison of the elements with an arbitrary object. With the `Find` functions, the argument is actually converted to the element type (`FString` in this case) before the search begins. With `IndexOfByKey`, the key is compared directly, supporting searches even when the key type isn't directly convertible to the element type.

`IndexOfByKey` works for any key type for which `operator==(ElementType, KeyType)` exists. `IndexOfByKey` will return the index of the first found element, or `INDEX_NONE` if no element was found:

```json
{
  "type": "code_snippet",
  "description": "",
  "snippet_type": "cpp_programming",
  "title": "",
  "code_preview": "int32 Index = StrArr.IndexOfByKey(TEXT(&quot;Hello&quot;));\n\t// Index == 3",
  "lines_of_code": 2,
  "id": 97999,
  "url_signature": "eyJzbmlwcGV0X2lkIjo5Nzk5OSwidXJsX2V4cGlyZXNfYXQiOiIyMDI2LTEyLTA2VDAyOjMzOjU4KzAwOjAwIn0=--6c78e8c4420329d16dee33de0e57576bbaad43f753dc47f3a30fcfcc525d1baf",
  "settings": {
    "is_hidden": false
  }
}
```

The `IndexOfByPredicate` function finds the index of the first element that matches the specified predicate, again returning the special `INDEX_NONE` value if none was found:

```json
{
  "type": "code_snippet",
  "description": "",
  "snippet_type": "cpp_programming",
  "title": "",
  "code_preview": "int32 Index = StrArr.IndexOfByPredicate([](const FString&amp; Str){\n\t\treturn Str.Contains(TEXT(&quot;r&quot;));\n\t});\n\t// Index == 2",
  "lines_of_code": 4,
  "id": 98000,
  "url_signature": "eyJzbmlwcGV0X2lkIjo5ODAwMCwidXJsX2V4cGlyZXNfYXQiOiIyMDI2LTEyLTA2VDAyOjMzOjU4KzAwOjAwIn0=--7af68fdb4f7c7a1976e37bd8a4aef7106a909ef4b1b6e979c4ee126753befcf1",
  "settings": {
    "is_hidden": false
  }
}
```

Instead of returning indices, we can return pointers back to the elements we find. `FindByKey` works like `IndexOfByKey`, comparing the elements to an arbitrary object, but returning a pointer to the element it finds. If it does not find an element, it will return `nullptr`:

```json
{
  "type": "code_snippet",
  "description": "",
  "snippet_type": "cpp_programming",
  "title": "",
  "code_preview": "auto* OfPtr  = StrArr.FindByKey(TEXT(&quot;of&quot;)));\n\tauto* ThePtr = StrArr.FindByKey(TEXT(&quot;the&quot;)));\n\t// OfPtr  == &amp;StrArr[1]\n\t// ThePtr == nullptr",
  "lines_of_code": 4,
  "id": 98001,
  "url_signature": "eyJzbmlwcGV0X2lkIjo5ODAwMSwidXJsX2V4cGlyZXNfYXQiOiIyMDI2LTEyLTA2VDAyOjMzOjU4KzAwOjAwIn0=--3134d21147963f647c5d57ed20df9183d69bbd683ec22aac47bc94ed1942c92e",
  "settings": {
    "is_hidden": false
  }
}
```

`FindByPredicate` can be used like `IndexOfByPredicate`, except that it returns pointer instead of an index:

```json
{
  "type": "code_snippet",
  "description": "",
  "snippet_type": "cpp_programming",
  "title": "",
  "code_preview": "auto* Len5Ptr = StrArr.FindByPredicate([](const FString&amp; Str){\n\t\treturn Str.Len() == 5;\n\t});\n\tauto* Len6Ptr = StrArr.FindByPredicate([](const FString&amp; Str){\n\t\treturn Str.Len() == 6;\n\t});\n\t// Len5Ptr == &amp;StrArr[2]\n\t// Len6Ptr == nullptr",
  "lines_of_code": 8,
  "id": 98002,
  "url_signature": "eyJzbmlwcGV0X2lkIjo5ODAwMiwidXJsX2V4cGlyZXNfYXQiOiIyMDI2LTEyLTA2VDAyOjMzOjU4KzAwOjAwIn0=--b9acabdccf24e04d758feec812ee41fe36f6d41d1205ab98c6eebbc3737fced4",
  "settings": {
    "is_hidden": false
  }
}
```

Finally, you can retrieve an array of elements matching a particular predicate with the `FilterByPredicate` function:

```json
{
  "type": "code_snippet",
  "description": "",
  "snippet_type": "cpp_programming",
  "title": "",
  "code_preview": "auto Filter = StrArray.FilterByPredicate([](const FString&amp; Str){\n\t\treturn !Str.IsEmpty() &amp;&amp; Str[0] &lt; TEXT(&#39;M&#39;);\n\t});",
  "lines_of_code": 3,
  "id": 98003,
  "url_signature": "eyJzbmlwcGV0X2lkIjo5ODAwMywidXJsX2V4cGlyZXNfYXQiOiIyMDI2LTEyLTA2VDAyOjMzOjU4KzAwOjAwIn0=--10adafd3791a92bab3b30480ef997b21f207cef5a743b2170a539c22aae24922",
  "settings": {
    "is_hidden": false
  }
}
```

## Removal

You can erase elements from the array using the `Remove` family of functions. The `Remove` function removes all elements that are considered equal to the element you provide, according to the element type's `operator==` function. For example:

```json
{
  "type": "code_snippet",
  "description": "",
  "snippet_type": "cpp_programming",
  "title": "",
  "code_preview": "TArray&lt;int32&gt; ValArr;\n\tint32 Temp[] = { 10, 20, 30, 5, 10, 15, 20, 25, 30 };\n\tValArr.Append(Temp, ARRAY_COUNT(Temp));\n\t// ValArr == [10,20,30,5,10,15,20,25,30]\n\n\tValArr.Remove(20);\n\t// ValArr == [10,30,5,10,15,25,30]",
  "lines_of_code": 7,
  "id": 98004,
  "url_signature": "eyJzbmlwcGV0X2lkIjo5ODAwNCwidXJsX2V4cGlyZXNfYXQiOiIyMDI2LTEyLTA2VDAyOjMzOjU4KzAwOjAwIn0=--52d1c9de8694d9ecd8b91a5d12df5448dee167274afea917b11bf7ae53c48758",
  "settings": {
    "is_hidden": false
  }
}
```

You can also use `RemoveSingle` to erase the first matching element in the array. This is useful if you know your array may contain duplicates and you only want to erase one, or as an optimization if you know that your array can only ever contain one matching element:

```json
{
  "type": "code_snippet",
  "description": "",
  "snippet_type": "cpp_programming",
  "title": "",
  "code_preview": "ValArr.RemoveSingle(30);\n\t// ValArr == [10,5,10,15,25,30]",
  "lines_of_code": 2,
  "id": 98005,
  "url_signature": "eyJzbmlwcGV0X2lkIjo5ODAwNSwidXJsX2V4cGlyZXNfYXQiOiIyMDI2LTEyLTA2VDAyOjMzOjU4KzAwOjAwIn0=--270f1191f5c4562c06b4d03b6c31bcf2aa59cebde72ad8f55d85851b31731510",
  "settings": {
    "is_hidden": false
  }
}
```

We can also remove elements by their zero-based index by using the `RemoveAt` function. You may wish to use `IsValidIndex` to verify that the array has an element with the index you plan to provide, as passing an invalid index to this function will cause a runtime error.:

```json
{
  "type": "code_snippet",
  "description": "",
  "snippet_type": "cpp_programming",
  "title": "",
  "code_preview": "ValArr.RemoveAt(2); // Removes the element at index 2\n\t// ValArr == [10,5,15,25,30]\n\n\tValArr.RemoveAt(99); // This will cause a runtime error as\n\t                       // there is no element at index 99",
  "lines_of_code": 5,
  "id": 98006,
  "url_signature": "eyJzbmlwcGV0X2lkIjo5ODAwNiwidXJsX2V4cGlyZXNfYXQiOiIyMDI2LTEyLTA2VDAyOjMzOjU4KzAwOjAwIn0=--430f51e31409279ffb11ea5c1dc047102b29bf0b4e35b4147305b65ced50015a",
  "settings": {
    "is_hidden": false
  }
}
```

We can also remove elements which match a predicate by using the `RemoveAll` function. For example, removing all values which are a multiple of 3:

```json
{
  "type": "code_snippet",
  "description": "",
  "snippet_type": "cpp_programming",
  "title": "",
  "code_preview": "ValArr.RemoveAll([](int32 Val) {\n\t\treturn Val % 3 == 0;\n\t});\n\t// ValArr == [10,5,25]",
  "lines_of_code": 4,
  "id": 98007,
  "url_signature": "eyJzbmlwcGV0X2lkIjo5ODAwNywidXJsX2V4cGlyZXNfYXQiOiIyMDI2LTEyLTA2VDAyOjMzOjU4KzAwOjAwIn0=--fd0913ff6815246078b320e602f37784502ff86ea33e5405d4cf62e23c86e2e8",
  "settings": {
    "is_hidden": false
  }
}
```

```json
{
  "type": "callout",
  "callout_type": "note",
  "blocks": [
    {
      "type": "paragraph",
      "content": "In all of these cases, when elements were removed, the elements that followed were shuffled down into lower indices, as there can never be holes left in the array.",
      "settings": {
        "is_hidden": false
      }
    }
  ],
  "settings": {
    "is_hidden": false
  }
}
```

The shuffling process has an overhead. If you don't really care what order the remaining elements are left in, this overhead can be reduced by using the `RemoveSwap`, `RemoveAtSwap` and `RemoveAllSwap` functions, which work like their non-swapping variants except that they don't guarantee the order of the remaining elements, enabling them to complete their tasks more quickly:

```json
{
  "type": "code_snippet",
  "description": "",
  "snippet_type": "cpp_programming",
  "title": "",
  "code_preview": "TArray&lt;int32&gt; ValArr2;\n\tfor (int32 i = 0; i != 10; ++i)\n\t\tValArr2.Add(i % 5);\n\t// ValArr2 == [0,1,2,3,4,0,1,2,3,4]\n\n\tValArr2.RemoveSwap(2);\n\t// ValArr2 == [0,1,4,3,4,0,1,3]\n\n\tValArr2.RemoveAtSwap(1);\n\t// ValArr2 == [0,3,4,3,4,0,1]\n",
  "lines_of_code": 15,
  "id": 98008,
  "url_signature": "eyJzbmlwcGV0X2lkIjo5ODAwOCwidXJsX2V4cGlyZXNfYXQiOiIyMDI2LTEyLTA2VDAyOjMzOjU4KzAwOjAwIn0=--a395f5cd87746aceb0e4b32c993b283ef676001b2ce995b3b5aeb42fe63df75d",
  "settings": {
    "is_hidden": false
  }
}
```

Finally, the `Empty` function will remove everything from the array:

```json
{
  "type": "code_snippet",
  "description": "",
  "snippet_type": "cpp_programming",
  "title": "",
  "code_preview": "ValArr2.Empty();\n\t// ValArr2 == []",
  "lines_of_code": 2,
  "id": 98009,
  "url_signature": "eyJzbmlwcGV0X2lkIjo5ODAwOSwidXJsX2V4cGlyZXNfYXQiOiIyMDI2LTEyLTA2VDAyOjMzOjU4KzAwOjAwIn0=--d38939ebe4c14ef697435ce9690d4800c732c9fafdcd2ff7b1c345d5036df1ae",
  "settings": {
    "is_hidden": false
  }
}
```

## Operators

Arrays are regular value types and as such can be copied by the standard copy constructor or assignment operator. As arrays strictly own their elements, copying an array is deep and so the new array will have its own copy of the elements:

```json
{
  "type": "code_snippet",
  "description": "",
  "snippet_type": "cpp_programming",
  "title": "",
  "code_preview": "TArray&lt;int32&gt; ValArr3;\n\tValArr3.Add(1);\n\tValArr3.Add(2);\n\tValArr3.Add(3);\n\n\tauto ValArr4 = ValArr3;\n\t// ValArr4 == [1,2,3];\n\tValArr4[0] = 5;\n\t// ValArr3 == [1,2,3];\n\t// ValArr4 == [5,2,3];",
  "lines_of_code": 10,
  "id": 98010,
  "url_signature": "eyJzbmlwcGV0X2lkIjo5ODAxMCwidXJsX2V4cGlyZXNfYXQiOiIyMDI2LTEyLTA2VDAyOjMzOjU4KzAwOjAwIn0=--f7a8a3e31cf42a53ad5b1a0369365aad6b56c3b70bfb215c3fbefc450f0d5638",
  "settings": {
    "is_hidden": false
  }
}
```

As an alternative to the `Append` function, you can concatenate arrays with `operator+=`:

```json
{
  "type": "code_snippet",
  "description": "",
  "snippet_type": "cpp_programming",
  "title": "",
  "code_preview": "ValArr4 += ValArr3;\n\t// ValArr4 == [5,2,3,1,2,3]",
  "lines_of_code": 2,
  "id": 98011,
  "url_signature": "eyJzbmlwcGV0X2lkIjo5ODAxMSwidXJsX2V4cGlyZXNfYXQiOiIyMDI2LTEyLTA2VDAyOjMzOjU4KzAwOjAwIn0=--10d9d7f4d3a95efe41929333b25093bfb634e68cf2c7f810049d139b0538de3b",
  "settings": {
    "is_hidden": false
  }
}
```

`TArray` also supports move semantics, which can be invoked using the `MoveTemp` function. After a move, the source array is guaranteed to be left empty:

```json
{
  "type": "code_snippet",
  "description": "",
  "snippet_type": "cpp_programming",
  "title": "",
  "code_preview": "ValArr3 = MoveTemp(ValArr4);\n\t// ValArr3 == [5,2,3,1,2,3]\n\t// ValArr4 == []",
  "lines_of_code": 3,
  "id": 98012,
  "url_signature": "eyJzbmlwcGV0X2lkIjo5ODAxMiwidXJsX2V4cGlyZXNfYXQiOiIyMDI2LTEyLTA2VDAyOjMzOjU4KzAwOjAwIn0=--680e18a69d34436b53ebd36b9c90472a39d792a0445db225a9543ae42a1fd3a9",
  "settings": {
    "is_hidden": false
  }
}
```

Arrays can be compared using the `operator==` and `operator!=`. The order of the elements are important — two arrays are only equal if they have the same number of elements in the same order. Elements are compared using their own `operator==`:

```json
{
  "type": "code_snippet",
  "description": "",
  "snippet_type": "cpp_programming",
  "title": "",
  "code_preview": "TArray&lt;FString&gt; FlavorArr1;\n\tFlavorArr1.Emplace(TEXT(&quot;Chocolate&quot;));\n\tFlavorArr1.Emplace(TEXT(&quot;Vanilla&quot;));\n\t// FlavorArr1 == [&quot;Chocolate&quot;,&quot;Vanilla&quot;]\n\n\tauto FlavorArr2 = Str1Array;\n\t// FlavorArr2 == [&quot;Chocolate&quot;,&quot;Vanilla&quot;]\n\n\tbool bComparison1 = FlavorArr1 == FlavorArr2;\n\t// bComparison1 == true\n",
  "lines_of_code": 25,
  "id": 98013,
  "url_signature": "eyJzbmlwcGV0X2lkIjo5ODAxMywidXJsX2V4cGlyZXNfYXQiOiIyMDI2LTEyLTA2VDAyOjMzOjU4KzAwOjAwIn0=--f6a83c6893aea52e904ce6d37b1b81b4790bed579b1a4db9493faa83d3325eb6",
  "settings": {
    "is_hidden": false
  }
}
```

## Heap

`TArray` has functions that support a binary heap data structure. A heap is a type of binary tree in which any parent node is equivalent to or ordered before all of its child nodes. When implemented as an array, the root node of the tree is at element 0 and the indices of the left and right child nodes of a node at index N are 2N+1 and 2N+2 respectively. The children are not in any particular order with respect to one another.

Any existing array can be turned into a heap by calling the `Heapify` function. This is overloaded to take a predicate or not, where the non-predicated version will use the element type's `operator<` to determine ordering:

```json
{
  "type": "code_snippet",
  "description": "",
  "snippet_type": "cpp_programming",
  "title": "",
  "code_preview": "TArray&lt;int32&gt; HeapArr;\n\tfor (int32 Val = 10; Val != 0; --Val)\n\t{\n\t\tHeapArr.Add(Val);\n\t}\n\t// HeapArr == [10,9,8,7,6,5,4,3,2,1]\n\tHeapArr.Heapify();\n\t// HeapArr == [1,2,4,3,6,5,8,10,7,9]",
  "lines_of_code": 8,
  "id": 98014,
  "url_signature": "eyJzbmlwcGV0X2lkIjo5ODAxNCwidXJsX2V4cGlyZXNfYXQiOiIyMDI2LTEyLTA2VDAyOjMzOjU4KzAwOjAwIn0=--3971c2789cb225412e03b67af94bce23b56659d2f06cb1933f77997ce7a2d373",
  "settings": {
    "is_hidden": false
  }
}
```

This is a visualization of the tree:

![image alt text](https://dev.epicgames.com/community/api/documentation/image/cf9d1918-b79c-4d56-b727-3b75ec3089bd)

The nodes in the tree can be read from left-to-right, top-to-bottom as the order of the elements in the heapified array. Note that the array isn't necessarily sorted after being transformed into a heap. While a sorted array would also be a valid heap, the heap structure definition is loose enough to allow multiple valid heaps for the same set of elements.

New elements can be added to the heap via the HeapPush function, reordering other nodes to maintain the heap:

```json
{
  "type": "code_snippet",
  "description": "",
  "snippet_type": "cpp_programming",
  "title": "",
  "code_preview": "HeapArr.HeapPush(4);\n\t// HeapArr == [1,2,4,3,4,5,8,10,7,9,6]",
  "lines_of_code": 2,
  "id": 98015,
  "url_signature": "eyJzbmlwcGV0X2lkIjo5ODAxNSwidXJsX2V4cGlyZXNfYXQiOiIyMDI2LTEyLTA2VDAyOjMzOjU4KzAwOjAwIn0=--425a59734d15f09f2dc1efcb23cad66a99ed8b3fcc53c0eed67d06ac00898d05",
  "settings": {
    "is_hidden": false
  }
}
```

![image alt text](https://dev.epicgames.com/community/api/documentation/image/1f3e88ac-70c4-47d9-951b-6b6296f784c5)

The `HeapPop` and `HeapPopDiscard` functions are used to remove the top node from the heap. The difference between the two is that the former takes a reference to an element type to return a copy of the top element, and the latter simply removes the top node without returning it in any way. Both functions result in the same change to the array, and the heap is again maintained by reordering other elements appropriately:

```json
{
  "type": "code_snippet",
  "description": "",
  "snippet_type": "cpp_programming",
  "title": "",
  "code_preview": "int32 TopNode;\n\tHeapArr.HeapPop(TopNode);\n\t// TopNode == 1\n\t// HeapArr == [2,3,4,6,4,5,8,10,7,9]",
  "lines_of_code": 4,
  "id": 98016,
  "url_signature": "eyJzbmlwcGV0X2lkIjo5ODAxNiwidXJsX2V4cGlyZXNfYXQiOiIyMDI2LTEyLTA2VDAyOjMzOjU4KzAwOjAwIn0=--32fabd96ca816d44e75710918e484c261c77c59be642a3b94e5682eb022bbff7",
  "settings": {
    "is_hidden": false
  }
}
```

![image alt text](https://dev.epicgames.com/community/api/documentation/image/b35a334b-1617-4cb8-ba43-e74907f8ba28)

`HeapRemoveAt` will remove an element from the array at a given index, and then reorder elements to maintain the heap:

```json
{
  "type": "code_snippet",
  "description": "",
  "snippet_type": "cpp_programming",
  "title": "",
  "code_preview": "HeapArr.HeapRemoveAt(1);\n\t// HeapArr == [2,4,4,6,9,5,8,10,7]",
  "lines_of_code": 2,
  "id": 98017,
  "url_signature": "eyJzbmlwcGV0X2lkIjo5ODAxNywidXJsX2V4cGlyZXNfYXQiOiIyMDI2LTEyLTA2VDAyOjMzOjU4KzAwOjAwIn0=--0907a1cdccb4a20ba4af02c06c42390bfa40e9fcd15f1f37f33880dc51bc5fae",
  "settings": {
    "is_hidden": false
  }
}
```

![image alt text](https://dev.epicgames.com/community/api/documentation/image/675ef883-c76b-4e42-93cb-107037bf9938)

```json
{
  "type": "callout",
  "callout_type": "note",
  "blocks": [
    {
      "type": "paragraph",
      "content": "<code>HeapPush</code>, <code>HeapPop</code>, <code>HeapPopDiscard</code> and <code>HeapRemoveAt</code> should only be called when the structure is already a valid heap, such as after a <code>Heapify</code> call, any other heap operation, or by manually manipulating the array into a heap.",
      "settings": {
        "is_hidden": false
      }
    }
  ],
  "settings": {
    "is_hidden": false
  }
}
```

Each of these functions, including `Heapify`, can take an optional binary predicate to determine the order of the node elements in the heap. By default, heap operations use the element type's `operator<` to determine order. When using a custom predicate, it is important to use the same predicate on all heap operations.

Finally, the top node of the heap can be inspected using `HeapTop`, without changing the array:

```json
{
  "type": "code_snippet",
  "description": "",
  "snippet_type": "cpp_programming",
  "title": "",
  "code_preview": "int32 Top = HeapArr.HeapTop();\n\t// Top == 2",
  "lines_of_code": 2,
  "id": 98018,
  "url_signature": "eyJzbmlwcGV0X2lkIjo5ODAxOCwidXJsX2V4cGlyZXNfYXQiOiIyMDI2LTEyLTA2VDAyOjMzOjU4KzAwOjAwIn0=--61adc3fe875708f3bdcc1cef66c51ac8d3474cf5f0db4fd1256cfb9ed459e581",
  "settings": {
    "is_hidden": false
  }
}
```

## Slack

Because arrays can resize, they use a variable amount of memory. To avoid reallocation every time elements are added, allocators usually provide more memory than was requested so that future `Add` calls don't pay a performance penalty for reallocation. Likewise, removing elements doesn't usually free memory. This leaves the array with slack elements, which are effectively pre-allocated element storage slots that are not currently in use. The amount of slack in an array is defined as the difference between the number of elements stored in the array and the number of elements that the array could store with the amount of memory it has allocated.

As a default-constructed array allocates no memory, the slack will initially be zero. You can find out how much slack there is in an array by using the `GetSlack` function. The maximum number of elements that the array can hold before the container reallocates can be obtained by the `Max` function. `GetSlack` is equivalent to the difference between `Max` and `Num`:

```json
{
  "type": "code_snippet",
  "description": "",
  "snippet_type": "cpp_programming",
  "title": "",
  "code_preview": "TArray&lt;int32&gt; SlackArray;\n\t// SlackArray.GetSlack() == 0\n\t// SlackArray.Num()      == 0\n\t// SlackArray.Max()      == 0\n\n\tSlackArray.Add(1);\n\t// SlackArray.GetSlack() == 3\n\t// SlackArray.Num()      == 1\n\t// SlackArray.Max()      == 4\n\n",
  "lines_of_code": 17,
  "id": 98019,
  "url_signature": "eyJzbmlwcGV0X2lkIjo5ODAxOSwidXJsX2V4cGlyZXNfYXQiOiIyMDI2LTEyLTA2VDAyOjMzOjU4KzAwOjAwIn0=--de283c2c0815091c422482c0fc88eae896077cf44a2f728175a3ed1198c16ea2",
  "settings": {
    "is_hidden": false
  }
}
```

The amount of slack in a container after a reallocation is decided by the allocator, so users should not rely on slack remaining constant.

Although slack management is not required, you can use it to your advantage to give the array optimization hints. For example, if you know you are about to add 100 new elements to the array, you can ensure you have a slack of at least 100 before adding, so that the array will not need to allocate memory while adding the new elements. The `Empty` function, mentioned above, takes an optional slack argument:

```json
{
  "type": "code_snippet",
  "description": "",
  "snippet_type": "cpp_programming",
  "title": "",
  "code_preview": "SlackArray.Empty();\n\t// SlackArray.GetSlack() == 0\n\t// SlackArray.Num()      == 0\n\t// SlackArray.Max()      == 0\n\tSlackArray.Empty(3);\n\t// SlackArray.GetSlack() == 3\n\t// SlackArray.Num()      == 0\n\t// SlackArray.Max()      == 3\n\tSlackArray.Add(1);\n\tSlackArray.Add(2);\n",
  "lines_of_code": 14,
  "id": 98020,
  "url_signature": "eyJzbmlwcGV0X2lkIjo5ODAyMCwidXJsX2V4cGlyZXNfYXQiOiIyMDI2LTEyLTA2VDAyOjMzOjU4KzAwOjAwIn0=--308b031e3a6202378c780471fe126a49b14c6b1b766c7a0d39c0b5ccea100387",
  "settings": {
    "is_hidden": false
  }
}
```

There is a `Reset` function which works similarly to Empty, except that it doesn't free memory if the requested slack is already provided by the current allocation. However, it will allocate more memory if the requested slack is larger:

```json
{
  "type": "code_snippet",
  "description": "",
  "snippet_type": "cpp_programming",
  "title": "",
  "code_preview": "SlackArray.Reset(0);\n\t// SlackArray.GetSlack() == 3\n\t// SlackArray.Num()      == 0\n\t// SlackArray.Max()      == 3\n\tSlackArray.Reset(10);\n\t// SlackArray.GetSlack() == 10\n\t// SlackArray.Num()      == 0\n\t// SlackArray.Max()      == 10",
  "lines_of_code": 8,
  "id": 98021,
  "url_signature": "eyJzbmlwcGV0X2lkIjo5ODAyMSwidXJsX2V4cGlyZXNfYXQiOiIyMDI2LTEyLTA2VDAyOjMzOjU4KzAwOjAwIn0=--8d23830fd11e0decd37e854dbab42172937d697f03491c5c097ab4055c39def2",
  "settings": {
    "is_hidden": false
  }
}
```

And finally, you can remove all slack with the `Shrink` function, which will resize the allocation to be the minimum size required to hold the current elements. `Shrink` does not have any effect on the elements in the array:

```json
{
  "type": "code_snippet",
  "description": "",
  "snippet_type": "cpp_programming",
  "title": "",
  "code_preview": "SlackArray.Add(5);\n\tSlackArray.Add(10);\n\tSlackArray.Add(15);\n\tSlackArray.Add(20);\n\t// SlackArray.GetSlack() == 6\n\t// SlackArray.Num()      == 4\n\t// SlackArray.Max()      == 10\n\tSlackArray.Shrink();\n\t// SlackArray.GetSlack() == 0\n\t// SlackArray.Num()      == 4\n",
  "lines_of_code": 11,
  "id": 98022,
  "url_signature": "eyJzbmlwcGV0X2lkIjo5ODAyMiwidXJsX2V4cGlyZXNfYXQiOiIyMDI2LTEyLTA2VDAyOjMzOjU4KzAwOjAwIn0=--20ea5fca917ebaa213a57379d8c72e14e35c01ca2f9d5ffa0c884da06d24bd28",
  "settings": {
    "is_hidden": false
  }
}
```

## Raw Memory

`TArray` is ultimately just a wrapper around allocated memory. It can be useful to treat it as such by direct modification of the bytes of the allocation and by creating elements yourself. `TArray` will always try to do the best it can with the information it has, but sometimes you may need to drop to a lower level.

```json
{
  "type": "callout",
  "callout_type": "warning",
  "blocks": [
    {
      "type": "paragraph",
      "content": "The following functions give you fast, low-level access to <code>TArray</code> and the data it holds, but, if used improperly,  give you the ability to put the container into invalid states and cause undefined behavior.  It is up to you to return the container to a valid state after invoking these functions but before any other regular function is called.",
      "settings": {
        "is_hidden": false
      }
    }
  ],
  "settings": {
    "is_hidden": false
  }
}
```

The `AddUninitialized` and `InsertUninitialized` functions will add some uninitialized space to the array. They work like the `Add` and `Insert` functions, respectively, but they will not call the constructor of the element type. This can be useful to avoid calling constructors. You might do this in cases like the following example, where you plan to overwrite the entire struct with a `Memcpy` call:

```json
{
  "type": "code_snippet",
  "description": "",
  "snippet_type": "cpp_programming",
  "title": "",
  "code_preview": "int32 SrcInts[] = { 2, 3, 5, 7 };\n\tTArray&lt;int32&gt; UninitInts;\n\tUninitInts.AddUninitialized(4);\n\tFMemory::Memcpy(UninitInts.GetData(), SrcInts, 4*sizeof(int32));\n\t// UninitInts == [2,3,5,7]",
  "lines_of_code": 5,
  "id": 98023,
  "url_signature": "eyJzbmlwcGV0X2lkIjo5ODAyMywidXJsX2V4cGlyZXNfYXQiOiIyMDI2LTEyLTA2VDAyOjMzOjU4KzAwOjAwIn0=--db88c49f546bfe7f2eec49ef7a8f7b18d3ed38894fba52801466f3e0d00cbf10",
  "settings": {
    "is_hidden": false
  }
}
```

You can also use this feature to reserve memory for objects which you plan to construct yourself:

```json
{
  "type": "code_snippet",
  "description": "",
  "snippet_type": "cpp_programming",
  "title": "",
  "code_preview": "TArray&lt;FString&gt; UninitStrs;\n\tUninitStrs.Emplace(TEXT(&quot;A&quot;));\n\tUninitStrs.Emplace(TEXT(&quot;D&quot;));\n\tUninitStrs.InsertUninitialized(1, 2);\n\tnew ((void*)(UninitStrs.GetData() + 1)) FString(TEXT(&quot;B&quot;));\n\tnew ((void*)(UninitStrs.GetData() + 2)) FString(TEXT(&quot;C&quot;));\n\t// UninitStrs == [&quot;A&quot;,&quot;B&quot;,&quot;C&quot;,&quot;D&quot;]",
  "lines_of_code": 7,
  "id": 98024,
  "url_signature": "eyJzbmlwcGV0X2lkIjo5ODAyNCwidXJsX2V4cGlyZXNfYXQiOiIyMDI2LTEyLTA2VDAyOjMzOjU4KzAwOjAwIn0=--5d7d5299f9d450e7247b5eeb18ca2cfb512d6df96dce67770a3bb2756408fafd",
  "settings": {
    "is_hidden": false
  }
}
```

`AddZeroed` and `InsertZeroed` work similarly, except they also zero the bytes of the added/inserted space:

```json
{
  "type": "code_snippet",
  "description": "",
  "snippet_type": "cpp_programming",
  "title": "",
  "code_preview": "struct S\n\t{\n\t\tS(int32 InInt, void* InPtr, float InFlt)\n\t\t\t: Int(InInt)\n\t\t\t, Ptr(InPtr)\n\t\t\t, Flt(InFlt)\n\t\t{\n\t\t}\n\t\tint32 Int;\n\t\tvoid* Ptr;\n",
  "lines_of_code": 15,
  "id": 98025,
  "url_signature": "eyJzbmlwcGV0X2lkIjo5ODAyNSwidXJsX2V4cGlyZXNfYXQiOiIyMDI2LTEyLTA2VDAyOjMzOjU4KzAwOjAwIn0=--c671d6b61bf8f84473dac87525f8267cca019bb172ff43c067c941f5588abda5",
  "settings": {
    "is_hidden": false
  }
}
```

There are also `SetNumUninitialized` and `SetNumZeroed` functions which work like `SetNum` except that, in the case where the new number is greater than the current one, the space for the new elements will be left uninitialized or bitwise-zeroed respectively. As with the `AddUninitialized` and `InsertUninitialized` functions, you should ensure that, if necessary, new elements are properly constructed into the new space if they need to be:

```json
{
  "type": "code_snippet",
  "description": "",
  "snippet_type": "cpp_programming",
  "title": "",
  "code_preview": "SArr.SetNumUninitialized(3);\n\tnew ((void*)(SArr.GetData() + 1)) S(5, (void*)0x12345678, 3.14);\n\tnew ((void*)(SArr.GetData() + 2)) S(2, (void*)0x87654321, 2.72);\n\t// SArr == [\n\t//   { Int: 0, Ptr: nullptr,    Flt: 0.0f  },\n\t//   { Int: 5, Ptr: 0x12345678, Flt: 3.14f },\n\t//   { Int: 2, Ptr: 0x87654321, Flt: 2.72f }\n\t// ]\n\n\tSArr.SetNumZeroed(5);\n",
  "lines_of_code": 17,
  "id": 98026,
  "url_signature": "eyJzbmlwcGV0X2lkIjo5ODAyNiwidXJsX2V4cGlyZXNfYXQiOiIyMDI2LTEyLTA2VDAyOjMzOjU4KzAwOjAwIn0=--e20846ac5ebf22478b914ae6aa090cb40c3ec8cf5ae89134136062784b3922d1",
  "settings": {
    "is_hidden": false
  }
}
```

```json
{
  "type": "callout",
  "callout_type": "warning",
  "blocks": [
    {
      "type": "paragraph",
      "content": "Use the \"Uninitialized\" and \"Zeroed\" families of functions carefully. If an element type includes a member that needs construction, or that doesn't have a valid bitwise-zeroed state, it can result in invalid array elements and undefined behavior. These functions are most useful on arrays of types that will likely never change, like FMatrix or FVector.",
      "settings": {
        "is_hidden": false
      }
    }
  ],
  "settings": {
    "is_hidden": false
  }
}
```

## Miscellaneous

The `BulkSerialize` function is a serialization function that can be used as an alternative `operator<<` in order to serialize the array as a block of raw bytes, rather than doing per-element serialization. This can improve performance with trivial elements, like a built-in type or a plain data struct.

The `CountBytes` and `GetAllocatedSize` functions are used to estimate how much memory is currently being utilized by the array. `CountBytes` takes an `FArchive`, while `GetAllocatedSize` can be called directly. These functions are typically used for stats reporting.

The `Swap` and `SwapMemory` functions both take two indices and will swap the value of the elements at those indices. They are equivalent except that `Swap` does some extra error checking on the indices and will assert if the indices are out of range.
