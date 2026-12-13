# Programming a Render in Movie Render Graph

> Source: https://dev.epicgames.com/documentation/en-us/unreal-engine/programming-a-render-in-mrg-in-unreal-engine

> Application Version: 5.8

Movie render graph scripting and concept discussion.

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

```cpp
import MovieGraphCreateConfigExample

MovieGraphCreateConfigExample.CreateIntermediateConfig()
```

or you can create one manually through the Content Browser by right clicking and selecting "Cinematics > Movie Render Graph Config" and applying the following 2 changes.

- On the "Global Output Settings" Node expose the `OutputResolution` by right clicking the node and selecting the checkbox in the context menu
- Expose the Output Resolution to a variable by right mouse clicking the `OutputResolution` pin of the "Global Output Settings" Node and selecting “promote to variable”

Your graph should look similar to this.

> [!NOTE]
> If you use the script, visually all nodes will turn entangled, you can just move them apart.

![ImageAltText](https://dev.epicgames.com/community/api/documentation/image/f2a61b0e-1a07-44be-98fc-ce27ea9b7fbe)

## Modifying User Exposed Parameters

![ImageAltText](https://dev.epicgames.com/community/api/documentation/image/769b84e9-d8ce-459b-a9f1-7ad6f91bf073)

With the new Movie Render Graph we now have the ability to surface per-property overrides as user parameters which are directly overridable in the details panel of the job, similar to how it’s done in Blueprints. Previously, we could only achieve this by creating our own variant of a MoviePipelineExecutorJob in C++ which required maintaining additional code and rebuilding the Editor. Furthermore you could only have one version of an Executor Job definition, which was less ideal for bigger projects that needed different attributes exposed for different kinds of renders. The graph makes it further easy for artists to directly see in the graph what path’s are taken when properties are modified.

In the next snippet we are going to override the exposed variable `CustomOutputRes` which appears on the Movie Render Queue Panel of the job.

```cpp
def set_user_exposed_variables(job:unreal.MoviePipelineExecutorJob):

    """Find user exposed variable CustomOutputResolution and modify"""

    graph = job.get_graph_preset()

    variables = graph.get_variables()

    if not variables:
```

<!-- truncated: 9 of 29 lines --> — see [source](programming-a-render-in-mrg-in-unreal-engine.md)

Discussion:

We first get the graph preset and iterate through the variables until we find "CustomOutputResolution", which we exposed in our graph, to override the render resolution of the rendered images. After that we set the new CustomOutputResolution attribute to a new resolution “720p”, and finally we set the enable state of the variable so that our override is actually applied.

If you wanted to test this on the job that you have in your Queue, you can grab a reference to a job, for example the first one in your queue, and run this function.

```cpp
#Get The queue subsystem to access the current queue

subsytem = unreal.get_editor_subsystem(unreal.MoviePipelineQueueSubsystem)

pipeline_queue = subsytem.get_queue()

#Get the first job

job = pipeline_queue.get_jobs()[0]
```

<!-- truncated: 9 of 13 lines --> — see [source](programming-a-render-in-mrg-in-unreal-engine.md)

If your code is successful, it will set the `Custom Output Resolution` To 720p (HD) - 1280x720.

![ImageAltText](https://dev.epicgames.com/community/api/documentation/image/5bf427fe-7e59-4897-85c4-24fd38c80e71)

## Modifying Default Parameters of Graph Node Settings

![ImageAltText](https://dev.epicgames.com/community/api/documentation/image/f86f2b11-bcf5-441d-aa5d-0d964e5016a7)

Even though the recommended way of managing overrides is to expose graph variables and hook them to the graph logic, you might have situations where you need to override settings directly on the nodes themselves. In other words, you might not have exposed user variables, but still want to modify the default values.

```cpp
@staticmethod

def set_global_output_settings_node(job:unreal.MoviePipelineExecutorJob):

    '''

    This example demonstrates how to make a modification to the global Output Settings

    Node to edit the default values. If you are interseted in just overriding some exposed
```

<!-- truncated: 9 of 45 lines --> — see [source](programming-a-render-in-mrg-in-unreal-engine.md)

In this example we first used the input pin of the "Globals" node as our entry point, and assumed that the connected node is `MovieGraphGlobalOutputSettingNode` which we created in this example.

> [!NOTE]
> To focus this example on the override of settings, we assume that the Input to the Globals (Outputs Node) is the Global Output Settings Node.

To test setting the global output settings node, you can run the following snippet which should set the resolution on the "Global Output Settings" node.

```cpp
#Get The queue subsystem to access the current queue

subsytem = unreal.get_editor_subsystem(unreal.MoviePipelineQueueSubsystem)

pipeline_queue = subsytem.get_queue()

#Get the first job

job = pipeline_queue.get_jobs()[0]
```

<!-- truncated: 9 of 13 lines --> — see [source](programming-a-render-in-mrg-in-unreal-engine.md)

## Movie Graph Traversal

This is an example of how you traverse your graph settings to visit every node using a depth first search. In the following example, we use the Globals nodes Pin as a starting point to search from right to left until we exhaust all nodes.

```cpp
graph = unreal.load_asset("/Game/YourGraph.YourGraph")

output_node = graph.get_output_node()

visisted = set()

def dfs(node, visisted=None):

    visited.add(node.get_name())
```

<!-- truncated: 9 of 43 lines --> — see [source](programming-a-render-in-mrg-in-unreal-engine.md)

Having a graph as shown in the image below, we are traversing the nodes and using the "pins" to find the next nodes to process. As different node types can have named pins, we need to keep a list of these properties when encountering a specific node type such as the `MovieGraphBranchNode` which we need to search for both the "True" and "False" Pins recursively. Nodes with a single input will only have an empty string on the pin.

![ImageAltText](https://dev.epicgames.com/community/api/documentation/image/7fd99980-59ef-45da-8b17-db56289f095c)

> [!NOTE]
> Graph Traversal will be one of the focus areas in the next release to make it easier to visit nodes with less code.

Additional examples on Graph operations can be found inside of `Content/Python/MovieGraphCreateConfigExample.py`.

## Additional Movie Render Graph Examples

Attached are two Python files that cover additonal functionality and usage cases with comments. You can import both and study their logic. The `MovieGraphEditorExample.py` offers a complete scripted example of how to create an automation, while reusable functions can be found in the `MovieGraphEditorExample.py` file.

```cpp
# Copyright Epic Games, Inc. All Rights Reserved.

# These examples showcase how to use scripting with movie render graph

import unreal

import MovieGraphCreateConfigExample as graph_helper

import MovieGraphEditorExampleHelpers
```

<!-- truncated: 9 of 213 lines --> — see [source](programming-a-render-in-mrg-in-unreal-engine.md)

MovieGraphEditorExample.py

```cpp
# Copyright Epic Games, Inc. All Rights Reserved.

#

#

# Helper functions for the Movie Render Graph, each function is a static method

# which helps testing individual functions in isolation. This module is used
```

<!-- truncated: 9 of 263 lines --> — see [source](programming-a-render-in-mrg-in-unreal-engine.md)
