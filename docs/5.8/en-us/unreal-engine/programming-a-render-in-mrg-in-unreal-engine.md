# Programming a Render in Movie Render Graph

> Source: https://dev.epicgames.com/documentation/en-us/unreal-engine/programming-a-render-in-mrg-in-unreal-engine

> Application Version: 5.8

This document focuses on Scripting with **Movie Render Graph** which is the successor of **Movie Render Queue**. Movie Render Graph (**MRG**) features a similar feature set to **MRQ** but configuration files are backed by a graph editor. The functionality in Queues and Executors is shared between both systems, but the actual Movie Config and Rendering is now split into two systems that use different Configurations and Functions.

The full runnable scripts and more examples will be available inside of `MovieGraphEditorExample.py` and `MovieGraphEditorExampleHelpers.py` which will be located in the folder `/Engine/Plugins/MovieScene/MovieRenderPipeline/ Content/Python/` and is at the moment attached at the end of the course for the time being. In this document we will be referring to code snippets from the python code and discuss the new concepts within the Movie Render Graph that we should be aware of.

#### Prerequisites

- Familiarize yourself with Movie Render Queue and Movie Render Graph documentation before continuing: [Movie Render Queue](animating-characters-and-objects/Sequencer/movie-render-pipeline#movierenderqueue) [Movie Render Graph](animating-characters-and-objects/Sequencer/movie-render-pipeline#movierendergraph)
- A Level Sequence and a Level to render (Shot)

## Simple Automation Example

The simplest way to render the same shots in an automated way repeatedly is by saving render jobs with specific settings in a Movie Pipeline Queue. Queues organize render jobs, applying preset settings and job properties, which streamlines authoring and managing render jobs.

In the Movie Render Window make sure to either add jobs to render or load a queue. If not done already, in the settings column, choose "replace with graph" and choose the created Movie Graph Setting. In Movie Render Queue Window under the section “Movie Graph Variables” you should see the exposed variable “Custom Output Resolution”

### Creating the Movie Graph Config UAsset

Let's first create an example graph that will help running our code examples. Our Config is based on the default Movie Render Graph Asset which you can either create by running the following snippet which will place a graph in `/Game/MyTests/IntermediateConfig`

```json
{
  "type": "code_snippet",
  "description": "",
  "snippet_type": "cpp_programming",
  "title": "",
  "code_preview": "import MovieGraphCreateConfigExample\n\nMovieGraphCreateConfigExample.CreateIntermediateConfig()",
  "lines_of_code": 3,
  "id": 232932,
  "url_signature": "eyJzbmlwcGV0X2lkIjoyMzI5MzIsInVybF9leHBpcmVzX2F0IjoiMjAyNi0xMi0wNlQwMjozOTo1MyswMDowMCJ9--8a7db6006e6c7ce23f62702b8e7403ebfe3832012c58fa8cebe69eeab7fbb497",
  "settings": {
    "is_hidden": false
  }
}
```

or you can create one manually through the Content Browser by right clicking and selecting "Cinematics > Movie Render Graph Config" and applying the following 2 changes.

- On the "Global Output Settings" Node expose the `OutputResolution` by right clicking the node and selecting the checkbox in the context menu
- Expose the Output Resolution to a variable by right mouse clicking the `OutputResolution` pin of the "Global Output Settings" Node and selecting “promote to variable”

Your graph should look similar to this.

```json
{
  "type": "callout",
  "callout_type": "note",
  "blocks": [
    {
      "type": "paragraph",
      "content": "If you use the script, visually all nodes will turn entangled, you can just move them apart.",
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

![ImageAltText](https://dev.epicgames.com/community/api/documentation/image/f2a61b0e-1a07-44be-98fc-ce27ea9b7fbe)

## Modifying User Exposed Parameters

![ImageAltText](https://dev.epicgames.com/community/api/documentation/image/769b84e9-d8ce-459b-a9f1-7ad6f91bf073)

With the new Movie Render Graph we now have the ability to surface per-property overrides as user parameters which are directly overridable in the details panel of the job, similar to how it’s done in Blueprints. Previously, we could only achieve this by creating our own variant of a MoviePipelineExecutorJob in C++ which required maintaining additional code and rebuilding the Editor. Furthermore you could only have one version of an Executor Job definition, which was less ideal for bigger projects that needed different attributes exposed for different kinds of renders. The graph makes it further easy for artists to directly see in the graph what path’s are taken when properties are modified.

In the next snippet we are going to override the exposed variable `CustomOutputRes` which appears on the Movie Render Queue Panel of the job.

```json
{
  "type": "code_snippet",
  "description": "",
  "snippet_type": "cpp_programming",
  "title": "",
  "code_preview": "def set_user_exposed_variables(job:unreal.MoviePipelineExecutorJob):\n\n    &quot;&quot;&quot;Find user exposed variable CustomOutputResolution and modify&quot;&quot;&quot;\n\n    graph = job.get_graph_preset()\n\n    variables = graph.get_variables()\n\n    if not variables:\n\n",
  "lines_of_code": 29,
  "id": 232933,
  "url_signature": "eyJzbmlwcGV0X2lkIjoyMzI5MzMsInVybF9leHBpcmVzX2F0IjoiMjAyNi0xMi0wNlQwMjozOTo1MyswMDowMCJ9--1e679db99643a64c048394c8bbc396c4dd6f0f704d5ff7e184e1c177c58a98d7",
  "settings": {
    "is_hidden": false
  }
}
```

Discussion:

We first get the graph preset and iterate through the variables until we find "CustomOutputResolution", which we exposed in our graph, to override the render resolution of the rendered images. After that we set the new CustomOutputResolution attribute to a new resolution “720p”, and finally we set the enable state of the variable so that our override is actually applied.

If you wanted to test this on the job that you have in your Queue, you can grab a reference to a job, for example the first one in your queue, and run this function.

```json
{
  "type": "code_snippet",
  "description": "",
  "snippet_type": "cpp_programming",
  "title": "",
  "code_preview": "#Get The queue subsystem to access the current queue\n\nsubsytem = unreal.get_editor_subsystem(unreal.MoviePipelineQueueSubsystem)\n\npipeline_queue = subsytem.get_queue()\n\n#Get the first job\n\njob = pipeline_queue.get_jobs()[0]\n\n",
  "lines_of_code": 13,
  "id": 232934,
  "url_signature": "eyJzbmlwcGV0X2lkIjoyMzI5MzQsInVybF9leHBpcmVzX2F0IjoiMjAyNi0xMi0wNlQwMjozOTo1MyswMDowMCJ9--c9de8b7fb099610ca6558848f52b952b408a5f426a613365285e8a7183cded8e",
  "settings": {
    "is_hidden": false
  }
}
```

If your code is successful, it will set the `Custom Output Resolution` To 720p (HD) - 1280x720.

![ImageAltText](https://dev.epicgames.com/community/api/documentation/image/5bf427fe-7e59-4897-85c4-24fd38c80e71)

## Modifying Default Parameters of Graph Node Settings

![ImageAltText](https://dev.epicgames.com/community/api/documentation/image/f86f2b11-bcf5-441d-aa5d-0d964e5016a7)

Even though the recommended way of managing overrides is to expose graph variables and hook them to the graph logic, you might have situations where you need to override settings directly on the nodes themselves. In other words, you might not have exposed user variables, but still want to modify the default values.

```json
{
  "type": "code_snippet",
  "description": "",
  "snippet_type": "cpp_programming",
  "title": "",
  "code_preview": "@staticmethod\n\ndef set_global_output_settings_node(job:unreal.MoviePipelineExecutorJob):\n\n    &#39;&#39;&#39;\n\n    This example demonstrates how to make a modification to the global Output Settings\n\n    Node to edit the default values. If you are interseted in just overriding some exposed\n\n",
  "lines_of_code": 45,
  "id": 232935,
  "url_signature": "eyJzbmlwcGV0X2lkIjoyMzI5MzUsInVybF9leHBpcmVzX2F0IjoiMjAyNi0xMi0wNlQwMjozOTo1MyswMDowMCJ9--d284b514e9b4e28cae80c8d37ab794cf46f8fcdabd74dfbaa4e2bcb179a55d24",
  "settings": {
    "is_hidden": false
  }
}
```

In this example we first used the input pin of the "Globals" node as our entry point, and assumed that the connected node is `MovieGraphGlobalOutputSettingNode` which we created in this example.

```json
{
  "type": "callout",
  "callout_type": "note",
  "blocks": [
    {
      "type": "paragraph",
      "content": "To focus this example on the override of settings, we assume that the Input to the Globals (Outputs Node) is the Global Output Settings Node.",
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

To test setting the global output settings node, you can run the following snippet which should set the resolution on the "Global Output Settings" node.

```json
{
  "type": "code_snippet",
  "description": "",
  "snippet_type": "cpp_programming",
  "title": "",
  "code_preview": "#Get The queue subsystem to access the current queue\n\nsubsytem = unreal.get_editor_subsystem(unreal.MoviePipelineQueueSubsystem)\n\npipeline_queue = subsytem.get_queue()\n\n#Get the first job\n\njob = pipeline_queue.get_jobs()[0]\n\n",
  "lines_of_code": 13,
  "id": 232936,
  "url_signature": "eyJzbmlwcGV0X2lkIjoyMzI5MzYsInVybF9leHBpcmVzX2F0IjoiMjAyNi0xMi0wNlQwMjozOTo1MyswMDowMCJ9--e5f524e0dbae744b54502939614c4c639c7c0cc0f0837607e48efeada9c6c869",
  "settings": {
    "is_hidden": false
  }
}
```

## Movie Graph Traversal

This is an example of how you traverse your graph settings to visit every node using a depth first search. In the following example, we use the Globals nodes Pin as a starting point to search from right to left until we exhaust all nodes.

```json
{
  "type": "code_snippet",
  "description": "",
  "snippet_type": "cpp_programming",
  "title": "",
  "code_preview": "graph = unreal.load_asset(&quot;/Game/YourGraph.YourGraph&quot;)\n\noutput_node = graph.get_output_node()\n\nvisisted = set()\n\ndef dfs(node, visisted=None):\n\n    visited.add(node.get_name())\n\n",
  "lines_of_code": 43,
  "id": 232937,
  "url_signature": "eyJzbmlwcGV0X2lkIjoyMzI5MzcsInVybF9leHBpcmVzX2F0IjoiMjAyNi0xMi0wNlQwMjozOTo1MyswMDowMCJ9--a7c0ca5a02545f93da584640a30975e9f97fd4554509441d984dd434e6c1d30a",
  "settings": {
    "is_hidden": false
  }
}
```

Having a graph as shown in the image below, we are traversing the nodes and using the "pins" to find the next nodes to process. As different node types can have named pins, we need to keep a list of these properties when encountering a specific node type such as the `MovieGraphBranchNode` which we need to search for both the "True" and "False" Pins recursively. Nodes with a single input will only have an empty string on the pin.

![ImageAltText](https://dev.epicgames.com/community/api/documentation/image/7fd99980-59ef-45da-8b17-db56289f095c)

```json
{
  "type": "callout",
  "callout_type": "note",
  "blocks": [
    {
      "type": "paragraph",
      "content": "Graph Traversal will be one of the focus areas in the next release to make it easier to visit nodes with less code.",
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

Additional examples on Graph operations can be found inside of `Content/Python/MovieGraphCreateConfigExample.py`.

## Additional Movie Render Graph Examples

Attached are two Python files that cover additonal functionality and usage cases with comments. You can import both and study their logic. The `MovieGraphEditorExample.py` offers a complete scripted example of how to create an automation, while reusable functions can be found in the `MovieGraphEditorExample.py` file.

```json
{
  "type": "code_snippet",
  "description": "",
  "snippet_type": "cpp_programming",
  "title": "",
  "code_preview": "# Copyright Epic Games, Inc. All Rights Reserved.\n\n# These examples showcase how to use scripting with movie render graph\n\nimport unreal\n\nimport MovieGraphCreateConfigExample as graph_helper\n\nimport MovieGraphEditorExampleHelpers\n\n",
  "lines_of_code": 213,
  "id": 232938,
  "url_signature": "eyJzbmlwcGV0X2lkIjoyMzI5MzgsInVybF9leHBpcmVzX2F0IjoiMjAyNi0xMi0wNlQwMjozOTo1MyswMDowMCJ9--2cedba403e79780ff83e26ed254c49972e974957f1ed5642cf9de0a9d63b6474",
  "settings": {
    "is_hidden": false
  }
}
```

MovieGraphEditorExample.py

```json
{
  "type": "code_snippet",
  "description": "",
  "snippet_type": "cpp_programming",
  "title": "",
  "code_preview": "# Copyright Epic Games, Inc. All Rights Reserved.\n\n#\n\n#\n\n# Helper functions for the Movie Render Graph, each function is a static method\n\n# which helps testing individual functions in isolation. This module is used\n\n",
  "lines_of_code": 263,
  "id": 232939,
  "url_signature": "eyJzbmlwcGV0X2lkIjoyMzI5MzksInVybF9leHBpcmVzX2F0IjoiMjAyNi0xMi0wNlQwMjozOTo1MyswMDowMCJ9--3792f0b63cee9ed53f22d910cfae3e740b3a6f1c884321bec1b4ee77f3e5c02b",
  "settings": {
    "is_hidden": false
  }
}
```
