# Coding in UE: Blueprint vs. C++

> Source: https://dev.epicgames.com/documentation/en-us/unreal-engine/coding-in-unreal-engine-blueprint-vs-cplusplus

> Application Version: 5.8

You can make an Unreal Engine (UE) project using only Blueprint or C++, but most projects benefit from using a mix of the two. So, how do you decide on the best mix of Blueprint and C++ for your project? This document provides guidance on how to answer that question.

## Programming vs. Scripting

To best know when to use Blueprint or C++, you must first understand the difference between programming and scripting.

- **Programming**: Instructions that define systems.
- **Scripting**: Instructions that define behaviors by interfacing with existing systems.

For example, you might use programming to define a vehicle system that handles the base functionality, such as acceleration and steering, and use scripting to define specific vehicle types, such as cars or boats.

In this context, C++ is a programming language, and Blueprint is a scripting language. However, it's not a clear distinction, as you can use C++ to define behaviors or use Blueprint to define systems. Additionally, there are times in projects where the lines between programming and scripting are blurred, and the best split between the two depends on the scenario.

```json
{
  "type": "callout",
  "callout_type": "note",
  "blocks": [
    {
      "type": "paragraph",
      "content": "Blueprint functions as a scripting language by interfacing with exposed UE functionality. Likewise, you can expose your custom functionality to Blueprints. For more information, see <a data-document-id=\"3223198\" href=\"https://dev.epicgames.com/documentation/unreal-engine/coding-in-unreal-engine-blueprint-vs-cplusplus?application_version=5.8\">Combining Blueprints and C++</a>.",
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

## Comparing Blueprint and C++

Because every project and team is unique, there is no "right choice" when deciding to use Blueprint or C++, but we recommend considering their strengths before you use them.

### Blueprint Strengths

- **Scripting**: Blueprint can more easily define behaviors.
- **Faster Iteration**: Blueprint is excellent for prototyping as it is quicker to create, modify, compile, and test Blueprint classes.
- **Broader Accessibility**: Blueprint's visual flow representation is easier to understand and use, making it accessible to visually-oriented programmers or non-programmers like designers and artists.
- **Greater Discoverability**: With Blueprint, it's easier to find and include API and asset references.
- **Safer Memory Model**: We designed Blueprints to have a safe memory model to avoid crashes.

### C++ Strengths

- **Programming**: C++ can more easily build new systems.
- **Faster Runtime Performance**: C++ is more performant, but the significance depends on context. See the Performance Concerns section below for more detailed information.
- **Broader Access**: C++ has access to lower-level UE functionality.
- **Broader Extensibility**: With C++, you can create and interface with external systems and libraries.
- **Greater Control**: C++ grants low-level control over systems, resources, and complex algorithms.
- **Smoother Collaboration**: C++ is stored as text, making it easier to diff, merge, and share between projects. However, you can use the [Unreal Diff Tool](https://dev.epicgames.com/documentation/unreal-engine/ue-diff-tool-in-unreal-engine?application_version=5.8) with Blueprints.
- **Better Scalability**: Large C++ files are easier to modify than large Blueprint graphs.
- **Better Debugging**: There are more powerful debugging tools for C++ than the [Blueprint Debugger](https://dev.epicgames.com/documentation/unreal-engine/blueprint-debugger-in-unreal-engine?application_version=5.8).

### Performance Concerns

Fundamentally, C++ is more performant than Blueprint because:

- C++ compiles into machine code that executes directly on the CPU.
- Blueprints compile into bytecode that executes on a virtual machine.

This means that Blueprint has additional script execution overhead. However, Blueprint and C++ performance differences are usually insignificant and depend on context. The following examples are contexts where you can expect the most impact:

- Core, low-level infrastructure.
- Tight loops that heavily use I/O or processing resources.
- Systems that process large data sets.
- Tick-dependent classes with many instances.
- Scenarios that benefit from multi-threading, as Blueprint does not support it.

```json
{
  "type": "callout",
  "callout_type": "tip",
  "blocks": [
    {
      "type": "paragraph",
      "content": "To improve performance, use timers or delegates to schedule work in Blueprints instead of using Tick.",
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

If you use Blueprint and have performance issues, profile your project with [Unreal Insights](https://dev.epicgames.com/documentation/unreal-engine/unreal-insights-in-unreal-engine?application_version=5.8) and optimize the most significant bottlenecks before considering [converting your Blueprint to C++](https://dev.epicgames.com/documentation/unreal-engine/coding-in-unreal-engine-blueprint-vs-cplusplus?application_version=5.8).

## Combining Blueprint and C++

The best approach to combine Blueprint and C++ is to use C++ as the foundation and build Blueprint classes on top of it. In practice, this means exposing your C++ to be usable from Blueprints.

You can expose C++ to Blueprint with the following methods:

- Create a Blueprint class that extends a C++ class and use [Metadata Specifiers](https://dev.epicgames.com/documentation/unreal-engine/metadata-specifiers-in-unreal-engine?application_version=5.8), like `UPROPERTY(BlueprintReadWrite)` or `UFUNCTION(BlueprintCallable)`, to expose specific elements.
- Create a C++ class that extends `UBlueprintFunctionLibrary` to expose the class's static functions.

In some less common cases, you may want to expose Blueprint to C++, which you may do with the following methods:

- Use the `UFUNCTION(BlueprintImplementableEvent)` specifier to define a pure virtual function you must implement in Blueprint.
- Use the `UFUNCTION(BlueprintNativeEvent)` specifier to define a virtual function you can optionally override in Blueprint.
- When creating a user interface, you can access a UserWidget created in Blueprint by using `UPROPERTY(meta=(BindWidget))`.

For more information on these methods, see the following pages:

- [C++ and Blueprint](https://dev.epicgames.com/documentation/unreal-engine/cpp-and-blueprints-example?application_version=5.8): A detailed example on creating a Blueprint-extendable C++ class.
- [Exposing C++ to Blueprints](https://dev.epicgames.com/documentation/unreal-engine/exposing-cplusplus-to-blueprints-visual-scripting-in-unreal-engine?application_version=5.8): Tips and tricks on writing Blueprint-friendly API.
- [Exposing Gameplay Elements to Blueprints](https://dev.epicgames.com/documentation/unreal-engine/exposing-gameplay-elements-to-blueprints-visual-scripting-in-unreal-engine?application_version=5.8): A technical guide for gameplay programmers on exposing gameplay elements to Blueprints.
- [Blueprint Function Library](https://dev.epicgames.com/documentation/unreal-engine/blueprint-function-libraries-in-unreal-engine?application_version=5.8): Learn how to use `UBlueprintFunctionLibrary`.
- [Lyra Sample Game](https://dev.epicgames.com/documentation/unreal-engine/lyra-sample-game-in-unreal-engine?application_version=5.8): Learn about the Lyra project, which has examples of each of the methods discussed above.

## Converting Blueprint to C++

If you want to convert your Blueprint to C++, you can start by using [Blueprint Header View](https://dev.epicgames.com/documentation/unreal-engine/an-overview-of-the-blueprint-header-view-in-unreal-engine?application_version=5.8) to generate a C++ header file for a Blueprint class or struct. The generated `.h` file contains all the variable and function declarations from your Blueprint, but you must convert your function implementation manually into the matching `.cpp` file.

After converting a Blueprint to C++, you may need to update references to use the new C++ class. If this results in many required updates, consider using [Core Redirects](https://dev.epicgames.com/documentation/unreal-engine/core-redirects-in-unreal-engine?application_version=5.8) to remap those references automatically.
