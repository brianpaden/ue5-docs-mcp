# Asynchronous Level Loading

> Source: https://dev.epicgames.com/documentation/en-us/unreal-engine/asynchronous-level-loading-in-unreal-engine

> Application Version: 5.8

```json
{
  "type": "callout",
  "callout_type": "warning",
  "blocks": [
    {
      "type": "paragraph",
      "content": "Asynchronous (async) loading is experimental. You might encounter race conditions and other issues when using this feature.",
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

To improve loading times when opening levels in the editor, Unreal Engine supports asynchronous (async) loading.

In Unreal Engine by default, loading happens synchronously on a single thread called the game thread. Loading involves deserializing assets, creating UObjects, and applying transformations until the world is loaded and ready to be displayed.

When using async level loading, parts of the loading process are delegated to worker threads that run asynchronously alongside the game thread. The async loading process is also split across multiple CPU cores so that computers with higher core counts can load worlds faster.

For more details on how async loading works in Unreal Engine, and how this feature was implemented, see [Mastering Async Loading in Unreal Engine](https://dev.epicgames.com/community/learning/knowledge-base/7Oxm/mastering-async-loading-in-unreal-engine).

## Set up Async Loading

```json
{
  "type": "callout",
  "callout_type": "note",
  "blocks": [
    {
      "type": "paragraph",
      "content": "To detect race conditions with the async loading tool, we recommend that your system has between 24 and 32GB of free memory after you have your editor running and your map loaded.",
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

The async loading tool includes an instrumenting compiler and runtime race detection. Follow these steps to set up the tool:

1. To activate the compiler, set `bEnableInstrumentation` to `true` in the `BuildConguration.xml` file in the branch you’re working on, then compile your project:
2. After you have compiled your project with instrumentation enabled, run the following command line to activate race detection:

This command runs race detection only when async loading is active to improve editor performance. Running an instrumented build when race detection is active is typically 10 to 20 times slower than a normal build. When race detection is not active, the instrumented build slowdown is only 1.5 to 3 times slower.

Running the race detection is not mandatory, but is considered best practice if you have a heavily modified engine or C++ code in your project, as it can detect threading bugs that might be hard to reproduce.

## Enable Async Loading by Default

After you test async loading using the console, you can set your project to use async loading by default by editing your DefaultEngine.ini and adding the following:

```json
{
  "type": "code_snippet",
  "description": "",
  "snippet_type": "config",
  "title": "",
  "code_preview": "[/Script/Engine.EditorStreamingSettings]\ns.AsyncLoadingThreadEnabled=True\n \ns.AllowMultithreadedLoading=True\n",
  "lines_of_code": 4,
  "id": 170631,
  "url_signature": "eyJzbmlwcGV0X2lkIjoxNzA2MzEsInVybF9leHBpcmVzX2F0IjoiMjAyNi0xMi0wNlQwMTo1MjozMiswMDowMCJ9--8dc4e4b68f17722e6b96febba02d587d8d6917ae8066438c4bcdebaed4ad5eb0",
  "settings": {
    "is_hidden": false
  }
}
```

## Async Loading Best Practices

When using async loading, follow these best practices:

- Avoid flushes of the loading pipeline as much as possible. Each flush requires worker threads to synchronize with the game thread, which stops them temporarily from running parallel to the game thread.
- Defer delegate registration to Postload or later during loading.
- Defer global system interactions to Postload or later during loading.
- Avoid UI interactions from functions called by the loader.
- Avoid transaction system interactions from functions called by the loader.
- Custom serialization code should touch only the object being serialized.
- Defer synchronous loads to Postload or later during loading.
- Avoid making decisions based on global variables from functions called by the loader.
