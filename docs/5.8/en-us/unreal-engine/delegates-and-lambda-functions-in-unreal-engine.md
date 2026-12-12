# Delegates

> Source: https://dev.epicgames.com/documentation/en-us/unreal-engine/delegates-and-lambda-functions-in-unreal-engine

> Application Version: 5.8

```json
{
  "type": "include",
  "excerpt_id": 2925,
  "excerpt_assignment_id": 3801,
  "blocks": [
    {
      "type": "paragraph",
      "content": "<strong>Delegates</strong> can call member functions on C++ objects in a generic, type-safe way. A delegate can be bound dynamically to a member function of an arbitrary object, calling the function on the object at a future time, even if the caller does not know the object`s type. Delegates are safe to copy. You can also pass them by value, but this is not recommended because this process will allocate memory on the heap; whenever possible, pass delegates by reference. There are three types of delegates supported by the Engine:",
      "settings": {
        "is_hidden": false
      }
    },
    {
      "type": "enhanced_list",
      "style": "unordered",
      "items": [
        [
          {
            "type": "paragraph",
            "content": "Single",
            "settings": {
              "is_hidden": false
            }
          }
        ],
        [
          {
            "type": "paragraph",
            "content": "<a data-document-id=\"3227462\" href=\"https://dev.epicgames.com/documentation/unreal-engine/multicast-delegates-in-unreal-engine?application_version=5.8\">Multicast</a>",
            "settings": {
              "is_hidden": false
            }
          }
        ],
        [
          {
            "type": "paragraph",
            "content": "<a data-document-id=\"3227458\" href=\"https://dev.epicgames.com/documentation/unreal-engine/dynamic-delegates-in-unreal-engine?application_version=5.8\">Dynamic (UObject, serializable)</a>",
            "settings": {
              "is_hidden": false
            }
          }
        ]
      ],
      "settings": {
        "is_hidden": false
      }
    }
  ],
  "excerpt_hash_id": "deYR",
  "settings": {
    "is_hidden": false
  }
}
```

## Declaring Delegates

To declare a delegate, use one of the macros below; select the macro based on the signature of the function (or functions) that you intend to bind to the delegate. Each macro features parameters for the new delegate type name, as well as the function's return type (if not `void`) and its parameters. Currently, delegate signatures support any combination of the following:

- Functions returning a value
- Functions declared as `const`
- Up to four "payload" variables
- Up to eight function parameters

Use this table to find the declaration macro to use to declare your delegate.

| Function signature | Declaration macro |
| --- | --- |
| `void Function()` | `DECLARE_DELEGATE(DelegateName)` |
| `void Function(Param1)` | `DECLARE_DELEGATE_OneParam(DelegateName, Param1Type)` |
| `void Function(Param1, Param2)` | `DECLARE_DELEGATE_TwoParams(DelegateName, Param1Type, Param2Type)` |
| `void Function(Param1, Param2, ...)` | `DECLARE_DELEGATE_<Num>Params(DelegateName, Param1Type, Param2Type, ...)` |
| `<RetValType> Function()` | `DECLARE_DELEGATE_RetVal(RetValType, DelegateName)` |
| `<RetValType> Function(Param1)` | `DECLARE_DELEGATE_RetVal_OneParam(RetValType, DelegateName, Param1Type)` |
| `<RetValType> Function(Param1, Param2)` | `DECLARE_DELEGATE_RetVal_TwoParams(RetValType, DelegateName, Param1Type, Param2Type)` |
| `<RetValType> Function(Param1, Param2, ...)` | `DECLARE_DELEGATE_RetVal_<Num>Params(RetValType, DelegateName, Param1Type, Param2Type, ...)` |

```json
{
  "type": "callout",
  "callout_type": "note",
  "blocks": [
    {
      "type": "paragraph",
      "content": "Delegate functions support the same <a href=\"programming-and-scripting/programming-language-implementation/unreal-engine-reflection-system/Functions#functionspecifiers\">Specifiers</a> as <a href=\"programming-and-scripting/programming-language-implementation/unreal-engine-reflection-system/Functions\">UFunctions</a>, but use the <code>UDELEGATE</code> macro instead of <code>UFUNCTION</code>. For example, the following code adds the <code>BlueprintAuthorityOnly</code> specifier to the <code>FInstigatedAnyDamageSignature</code> delegate:",
      "settings": {
        "is_hidden": false
      }
    },
    {
      "type": "code_snippet",
      "description": "",
      "snippet_type": "cpp_programming",
      "title": "",
      "code_preview": "UDELEGATE(BlueprintAuthorityOnly)\n\tDECLARE_DYNAMIC_MULTICAST_DELEGATE_FourParams(FInstigatedAnyDamageSignature, float, Damage, const UDamageType*, DamageType, AActor*, DamagedActor, AActor*, DamageCauser);",
      "lines_of_code": 2,
      "id": 231389,
      "url_signature": "eyJzbmlwcGV0X2lkIjoyMzEzODksInVybF9leHBpcmVzX2F0IjoiMjAyNi0xMi0wNlQwMjozNDowMSswMDowMCJ9--50f0ecb062a5961a401662d2abf794caf47f760ddb5fb5802a63ff24c6f1020a",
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

Variations of the macros above for multi-cast, dynamic, and wrapped delegates are as follows:

- DECLARE\_MULTICAST\_DELEGATE...
- DECLARE\_DYNAMIC\_DELEGATE...
- DECLARE\_DYNAMIC\_MULTICAST\_DELEGATE...
- DECLARE\_DYNAMIC\_DELEGATE...
- DECLARE\_DYNAMIC\_MULTICAST\_DELEGATE...

Delegate signature declarations can exist at global scope, within a namespace, or even within a class declaration. These declarations may not exist within the body of a function.

See [Dynamic Delegates](https://dev.epicgames.com/documentation/unreal-engine/dynamic-delegates-in-unreal-engine?application_version=5.8) and [Multi-cast Delegates](https://dev.epicgames.com/documentation/unreal-engine/multicast-delegates-in-unreal-engine?application_version=5.8) for more information on declaring these types of delegates.

## Binding Delegates

The delegate system understands certain types of objects, and additional features are enabled when using these objects. If you bind a delegate to a member of a
UObject or shared pointer class, the delegate system can keep a weak reference to the object, so that if the object gets destroyed out from underneath the delegate,
you will be able to handle these cases by calling `IsBound` or `ExecuteIfBound` functions. Note the special binding syntax for the various types of supported objects.

| Function | Description |
| --- | --- |
| `Bind` | Binds to an existing delegate object. |
| `BindStatic` | Binds a raw C++ pointer global function delegate. |
| `BindRaw` | Binds a raw C++ pointer delegate. Since raw pointers do not use any sort of reference, calling `Execute` or `ExecuteIfBound` after deleting the target object is unsafe. |
| `BindLambda` | Binds a functor. This is generally used for lambda functions. |
| `BindSP` | Binds a shared pointer-based member function delegate. Shared pointer delegates keep a weak reference to your object. You can use `ExecuteIfBound` to call them. |
| `BindUObject` | Binds a `UObject` member function delegate. `UObject` delegates keep a weak reference to the `UObject` you target. You can use `ExecuteIfBound` to call them. |
| `UnBind` | Unbinds this delegate. |

See `DelegateSignatureImpl.inl` (located in `..\Engine\Source\Runtime\Core\Public\Templates\`) for the variations, arguments, and implementations of these functions.

### Payload Data

When binding to a delegate, you can pass payload data along. These are arbitrary variables that will be passed directly to any bound function when it is invoked. This is really
useful as it allows you to store parameters within the delegate itself at bind-time. All delegate types (except for "dynamic") support payload variables automatically.
This example passes two custom variables, a bool and an int32 to a delegate. Then when the delegate is invoked, these parameters will be passed to your bound function. The
extra variable arguments must always be accepted after the delegate type parameter arguments.

```json
{
  "type": "code_snippet",
  "description": "",
  "snippet_type": "cpp_programming",
  "title": "",
  "code_preview": "MyDelegate.BindRaw( &amp;MyFunction, true, 20 );",
  "lines_of_code": 1,
  "id": 231390,
  "url_signature": "eyJzbmlwcGV0X2lkIjoyMzEzOTAsInVybF9leHBpcmVzX2F0IjoiMjAyNi0xMi0wNlQwMjozNDowMSswMDowMCJ9--75952323bcdf77ef487227598725dbec34b20c74ee7bc54794b31d9bf3dd99f0",
  "settings": {
    "is_hidden": false
  }
}
```

## Executing Delegates

```json
{
  "type": "include",
  "excerpt_id": 2926,
  "excerpt_assignment_id": 3802,
  "blocks": [
    {
      "type": "paragraph",
      "content": "The function bound to a delegate is executed by calling the delegate's <code>Execute()</code> function. You must check if delegates are \"bound\" before executing them.  This is to make the\ncode more safe as there may be cases where delegates have return values and output parameters that are uninitialized and subsequently accessed.  Executing an unbound delegate\ncould actually scribble over memory in some instances. You can call <code>IsBound()</code> to check if the delegate is safe to execute.  Also, for delegates that have no return value,\nyou can call <code>ExecuteIfBound()</code>, but be wary of output parameters that may be left uninitialized.",
      "settings": {
        "is_hidden": false
      }
    },
    {
      "type": "enhanced_table",
      "widths": null,
      "rows": [
        [
          [
            {
              "type": "enhanced_table_header",
              "content": "Execution Functions",
              "settings": {
                "is_hidden": false
              }
            }
          ],
          [
            {
              "type": "enhanced_table_header",
              "content": "Description",
              "settings": {
                "is_hidden": false
              }
            }
          ]
        ],
        [
          [
            {
              "type": "paragraph",
              "content": "<code>Execute</code>",
              "settings": {
                "is_hidden": false
              }
            }
          ],
          [
            {
              "type": "paragraph",
              "content": "Executes a delegate without checking its bindings",
              "settings": {
                "is_hidden": false
              }
            }
          ]
        ],
        [
          [
            {
              "type": "paragraph",
              "content": "<code>ExecuteIfBound</code>",
              "settings": {
                "is_hidden": false
              }
            }
          ],
          [
            {
              "type": "paragraph",
              "content": "Checks that a delegate is bound, and if so, calls Execute",
              "settings": {
                "is_hidden": false
              }
            }
          ]
        ],
        [
          [
            {
              "type": "paragraph",
              "content": "<code>IsBound</code>",
              "settings": {
                "is_hidden": false
              }
            }
          ],
          [
            {
              "type": "paragraph",
              "content": "Checks whether or not a delegate is bound, often before code that includes an <code>Execute</code> call",
              "settings": {
                "is_hidden": false
              }
            }
          ]
        ]
      ],
      "settings": {
        "is_hidden": false
      }
    },
    {
      "type": "paragraph",
      "content": "See <a data-document-id=\"3227462\" href=\"https://dev.epicgames.com/documentation/unreal-engine/multicast-delegates-in-unreal-engine?application_version=5.8\">Multi-cast Delegates</a> for details on executing multi-cast delegates.",
      "settings": {
        "is_hidden": false
      }
    }
  ],
  "excerpt_hash_id": "N5rr",
  "settings": {
    "is_hidden": false
  }
}
```

## Example Usage

Suppose you have a class with a method that you would like to be able to call from anywhere:

```json
{
  "type": "code_snippet",
  "description": "",
  "snippet_type": "cpp_programming",
  "title": "",
  "code_preview": "class FLogWriter\n\t{\n\t\tvoid WriteToLog(FString);\n\t};",
  "lines_of_code": 4,
  "id": 231391,
  "url_signature": "eyJzbmlwcGV0X2lkIjoyMzEzOTEsInVybF9leHBpcmVzX2F0IjoiMjAyNi0xMi0wNlQwMjozNDowMSswMDowMCJ9--cc0bfb1131656842c1bc125ae8a6b9c4a7233af2103d0fd438f483b911147970",
  "settings": {
    "is_hidden": false
  }
}
```

To call the WriteToLog function, we will need to create a delegate type for that function`s signature. To do this, you will first declare the delegate using one of the macros
below. For example, here is a simple delegate type:

```json
{
  "type": "code_snippet",
  "description": "",
  "snippet_type": "cpp_programming",
  "title": "",
  "code_preview": "DECLARE_DELEGATE_OneParam(FStringDelegate, FString);",
  "lines_of_code": 1,
  "id": 231392,
  "url_signature": "eyJzbmlwcGV0X2lkIjoyMzEzOTIsInVybF9leHBpcmVzX2F0IjoiMjAyNi0xMi0wNlQwMjozNDowMSswMDowMCJ9--2f5386bf1566c6312dd0cdf6f055478593ada768e20c7388dfc5da5b45389966",
  "settings": {
    "is_hidden": false
  }
}
```

This creates a delegate type called `FStringDelegate` that takes a single parameter of type `FString`.

Here is an example of how you would use this `FStringDelegate` in a class:

```json
{
  "type": "code_snippet",
  "description": "",
  "snippet_type": "cpp_programming",
  "title": "",
  "code_preview": "class FMyClass\n\t{\n\t\tFStringDelegate WriteToLogDelegate;\n\t};",
  "lines_of_code": 4,
  "id": 231393,
  "url_signature": "eyJzbmlwcGV0X2lkIjoyMzEzOTMsInVybF9leHBpcmVzX2F0IjoiMjAyNi0xMi0wNlQwMjozNDowMSswMDowMCJ9--b2316b2de7fb1977c515cb42a8d30bf6c246040cad2b3b509f65738baa0830c8",
  "settings": {
    "is_hidden": false
  }
}
```

This allows your class to hold a pointer to a method in an arbitrary class. The only thing the class really knows about this delegate is its function signature.

Now, to assign the delegate, simply create an instance of your delegate class, passing along the class that owns the method as a template parameter. You will also pass the
instance of your object and the actual function address of the method. So, here we will create an instance of our `FLogWriter` class, then create a delegate for the `WriteToLog`
method of that object instance:

```json
{
  "type": "code_snippet",
  "description": "",
  "snippet_type": "cpp_programming",
  "title": "",
  "code_preview": "TSharedRef&lt;FLogWriter&gt; LogWriter(new FLogWriter());\n\n\tWriteToLogDelegate.BindSP(LogWriter, &amp;FLogWriter::WriteToLog);",
  "lines_of_code": 3,
  "id": 231394,
  "url_signature": "eyJzbmlwcGV0X2lkIjoyMzEzOTQsInVybF9leHBpcmVzX2F0IjoiMjAyNi0xMi0wNlQwMjozNDowMSswMDowMCJ9--6c11dae25605a536246c311e9864b790dd24aa87c932b0bc8949fa21ef5c75dd",
  "settings": {
    "is_hidden": false
  }
}
```

You have just dynamically bound a delegate to a method of a class! Pretty simple, right?

Note that the SP part of `BindSP` stands for shared pointer, because we are binding to an object that is owned by a shared pointer. There are versions for different
object types, such as BindRaw() and BindUObject().

Now, your `WriteToLog` method can be called by FMyClass without it even knowing anything about the `FLogWriter` class! To call your delegate, just use the `Execute()` method:

```json
{
  "type": "code_snippet",
  "description": "",
  "snippet_type": "cpp_programming",
  "title": "",
  "code_preview": "WriteToLogDelegate.Execute(TEXT(&quot;Delegates are great!&quot;));",
  "lines_of_code": 1,
  "id": 231395,
  "url_signature": "eyJzbmlwcGV0X2lkIjoyMzEzOTUsInVybF9leHBpcmVzX2F0IjoiMjAyNi0xMi0wNlQwMjozNDowMSswMDowMCJ9--8d151a717a53786cd5073e11fd9f4b916b7ec811bf9342dd7eebc631611d471a",
  "settings": {
    "is_hidden": false
  }
}
```

If you call Execute() before binding a function to the delegate, an assertion will be triggered. In many cases, you will instead want to do this:

```json
{
  "type": "code_snippet",
  "description": "",
  "snippet_type": "cpp_programming",
  "title": "",
  "code_preview": "WriteToLogDelegate.ExecuteIfBound(TEXT(&quot;Only executes if a function was bound!&quot;));",
  "lines_of_code": 1,
  "id": 231396,
  "url_signature": "eyJzbmlwcGV0X2lkIjoyMzEzOTYsInVybF9leHBpcmVzX2F0IjoiMjAyNi0xMi0wNlQwMjozNDowMSswMDowMCJ9--20a56404977ab5d8fcc90fc27a698803acc04aceb847e8e64eb15a32092e7659",
  "settings": {
    "is_hidden": false
  }
}
```
