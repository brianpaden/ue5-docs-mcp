# Visual Studio Tips and Tricks

> Source: https://dev.epicgames.com/documentation/en-us/unreal-engine/visual-studio-tips-and-tricks-in-unreal-engine

> Application Version: 5.8

## Immediate Window

| Command | Description |
| --- | --- |
| `{,,UnrealEditor-Core}::PrintScriptCallstack()` | Blueprint callstack |
| `{,,UnrealEditor-Core}::GFrameNumber` | Current frame number (also works as breakpoint condition) |
| `{,,UnrealEditor-Core}::GPlayInEditorID` | PIE ID (useful for multiplayer, also works as breakpoint condition) |
| `UnrealEditor-Engine!GPlayInEditorContextString` | PIE window name (useful for multiplayer) |

## Quick Reference

### Disabling/Enabling Optimizations

The following macros will disable and enable compiler optimization for the file you add them to:

```json
{
  "type": "code_snippet",
  "description": "",
  "snippet_type": "cpp_programming",
  "title": "",
  "code_preview": "UE_DISABLE_OPTIMIZATION\n\tUE_ENABLE_OPTIMIZATION",
  "lines_of_code": 2,
  "id": 137624,
  "url_signature": "eyJzbmlwcGV0X2lkIjoxMzc2MjQsInVybF9leHBpcmVzX2F0IjoiMjAyNi0xMi0wNlQwMjozNDowMiswMDowMCJ9--6c74a4ad4031bc27a11723ce173fa83824d55fcd8469d2f3fc4a4a6dbd90da8d",
  "settings": {
    "is_hidden": false
  }
}
```

When optimization is disabled, code will execute exactly as you wrote it without removing temporary or debugging variables you would need during traces or step-by-step debug sessions. This is useful when you want to selectively debug files without using a full Debug build.

### Debug Lines

**Debug lines** refer to lines drawn in the viewport, usually to show the path of line traces or paths. To use them, you need to include `DrawDebugHelpers.h`. The following code illustrates how to use `DrawDebugLine`:

```json
{
  "type": "code_snippet",
  "description": "",
  "snippet_type": "cpp_programming",
  "title": "",
  "code_preview": "#include &quot;DrawDebugHelpers.h&quot;\n\tDrawDebugLine(GetWorld(), START, END, FColor::Green);",
  "lines_of_code": 2,
  "id": 137625,
  "url_signature": "eyJzbmlwcGV0X2lkIjoxMzc2MjUsInVybF9leHBpcmVzX2F0IjoiMjAyNi0xMi0wNlQwMjozNDowMiswMDowMCJ9--41974826b6eedd1717a93b214ba994b46aaa664a7bc8d1b246229b3f05b3ca35",
  "settings": {
    "is_hidden": false
  }
}
```

`DrawDebugHelpers` has numerous debug drawers in addition to standard debug lines. These include:

**Primitive Shapes**

```json
{
  "type": "code_snippet",
  "description": "",
  "snippet_type": "cpp_programming",
  "title": "",
  "code_preview": "+ DrawDebugBox\n\t+ DrawDebugSphere\n\t+ DrawDebugCapsule\n\t+ DrawDebugCylinder\n\t+ DrawDebugPlane\n\t+ DrawDebugCone\n\t+ DrawDebugPoint",
  "lines_of_code": 7,
  "id": 137626,
  "url_signature": "eyJzbmlwcGV0X2lkIjoxMzc2MjYsInVybF9leHBpcmVzX2F0IjoiMjAyNi0xMi0wNlQwMjozNDowMiswMDowMCJ9--f3c0ac7643730ec0dcb1e4b53ea98e7d83fe3c1078e02a07919cee63c35b1e48",
  "settings": {
    "is_hidden": false
  }
}
```

**Solid Shapes**

```json
{
  "type": "code_snippet",
  "description": "",
  "snippet_type": "cpp_programming",
  "title": "",
  "code_preview": "+ DrawDebugSolidBox\n\t+ DrawDebugSolidPlane",
  "lines_of_code": 2,
  "id": 137627,
  "url_signature": "eyJzbmlwcGV0X2lkIjoxMzc2MjcsInVybF9leHBpcmVzX2F0IjoiMjAyNi0xMi0wNlQwMjozNDowMiswMDowMCJ9--23c06f73fcaf2a9bade64d9b19b3d52b4aa1e844ff98d30e56fbf691a96f8e4e",
  "settings": {
    "is_hidden": false
  }
}
```

**Other Common Shapes**

```json
{
  "type": "code_snippet",
  "description": "",
  "snippet_type": "cpp_programming",
  "title": "",
  "code_preview": "+ DrawDebugFrustrum\n\t+ DrawDebugCamera\n\t+ DrawDebugCrosshairs",
  "lines_of_code": 3,
  "id": 137628,
  "url_signature": "eyJzbmlwcGV0X2lkIjoxMzc2MjgsInVybF9leHBpcmVzX2F0IjoiMjAyNi0xMi0wNlQwMjozNDowMiswMDowMCJ9--1f2ca4aa38232a590c5d7cb7464ebc50cb40c72c6dc4779a5c899a603b321e22",
  "settings": {
    "is_hidden": false
  }
}
```

**Meshes**

```json
{
  "type": "code_snippet",
  "description": "",
  "snippet_type": "cpp_programming",
  "title": "",
  "code_preview": "+ DrawDebugMesh",
  "lines_of_code": 1,
  "id": 137629,
  "url_signature": "eyJzbmlwcGV0X2lkIjoxMzc2MjksInVybF9leHBpcmVzX2F0IjoiMjAyNi0xMi0wNlQwMjozNDowMiswMDowMCJ9--770ba6a6cfe18ca766b3099f5c01c24138e51eed3c9c510ee46181e3b6195e14",
  "settings": {
    "is_hidden": false
  }
}
```

### Debug Text

The following code provides an example of how to write debug text to the screen. This mirrors the functionality in the **Print String** Blueprint node.

```json
{
  "type": "code_snippet",
  "description": "",
  "snippet_type": "cpp_programming",
  "title": "",
  "code_preview": "#include &quot;Engine/Engine.h&quot;\n\tFString MyDebugString = FString::Printf(TEXT(&quot;MyVelocity(%s)&quot;), *MyVelocity.ToCompactString());\n\tGEngine-&gt;AddOnScreenDebugMessage(INDEX_NONE, 0.f, FColor::Yellow, MyDebugString, false, FVector2D::UnitVector * 1.2f);",
  "lines_of_code": 3,
  "id": 137630,
  "url_signature": "eyJzbmlwcGV0X2lkIjoxMzc2MzAsInVybF9leHBpcmVzX2F0IjoiMjAyNi0xMi0wNlQwMjozNDowMiswMDowMCJ9--bb2df7c3a283e3f3ecfca3e2d7e2e689b554b3e3bd22fd086c55ff3acb5c8aeb",
  "settings": {
    "is_hidden": false
  }
}
```

The `FString::Printf` function can take string format parameters, providing a way to quickly compose strings that include variables. You need to include `Engine.h` to gain access to `GEngine` so you can call `AddOnScreenDebugMessage`. For more information on how to use string formatting, refer to [String Handling in Unreal Engine](https://dev.epicgames.com/documentation/unreal-engine/string-handling-in-unreal-engine?application_version=5.8).

### Enum to String

Enums can be converted to strings by calling `GetNameStringByValue` from a static `UEnum` and providing it with the value you want to get the name of. You must initialize the `UEnum` with a `StaticEnum` of the same type as the enum whose value you are passing in.

```json
{
  "type": "code_snippet",
  "description": "",
  "snippet_type": "cpp_programming",
  "title": "",
  "code_preview": "EMyEnum::Type MyVariable;\n\tstatic const UEnum* Enum = StaticEnum&lt;EMyEnum::Type&gt;();\n\tEnum-&gt;GetNameStringByValue(MyVariable);",
  "lines_of_code": 3,
  "id": 137631,
  "url_signature": "eyJzbmlwcGV0X2lkIjoxMzc2MzEsInVybF9leHBpcmVzX2F0IjoiMjAyNi0xMi0wNlQwMjozNDowMiswMDowMCJ9--ac609c93ebdf250e0c4e1b8c9fc947a4817f01a4cb87f82c0e35459d17d09cb6",
  "settings": {
    "is_hidden": false
  }
}
```

## Fixing the Configuration Combobox Width

The default solution configuration combobox is too small to see the full name of the option currently selected. To fix that, right-click on the **toolbar**, select **Customize**, select the **Commands** tab, select the **radio Toolbar > Standard**, scroll down to the **Solution Configurations**, click on **Modify Selection**, and put in the width you would like. A width of 200 is typically useful.

![Fixing the configuration combobox](https://dev.epicgames.com/community/api/documentation/image/69237c88-b481-4002-8e77-1786741b503d)

## Speeding up Visual Studio 2019

Visual Studio 2019 can be slow when working with Unreal projects. The following are a few strategies that might improve performance for you:

### Debugging Is Slow

Try disabling the following settings in **Option > Debugging > General**:

- Uncheck **Enable Diagnostic Tools** while debugging.
- Uncheck **Show elapsed time PerfTip** while debugging.

### Perforce Visual Studio history Shows Above Every Method

![Showing P4VS history](https://dev.epicgames.com/community/api/documentation/image/243dbcf8-4d1f-434a-9b2b-3a1a19874fe5)

To stop the Perforce Visual Studio history from showing above every method, uncheck **Tools > Options > Text Editor\All Languages\CodeLens > Enable CodeLens**.

### Visual Studio Is Slow when Opening Solutions or Debugging

If you are using another plugin for symbol searching, such as Visual Assist, you can disable the Intellisense database to prevent it from parsing the solution. This can be done from:
**Tools** > **Options** > **Text Editor** > **C/C++** > **Advanced** > Set **Disable Database = true**.
