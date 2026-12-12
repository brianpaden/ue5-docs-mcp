# Working with PCG and LLMs Using Unreal MCP

> Source: https://dev.epicgames.com/documentation/en-us/unreal-engine/working-with-pcg-and-llms-using-unreal-mcp-in-unreal-engine

> Application Version: 5.8

The [Unreal MCP](https://dev.epicgames.com/documentation/unreal-engine/unreal-mcp-in-unreal-editor?application_version=5.8) server provides LLM-driven access to Unreal Engine and can interact with a variety of engine systems and editor workflows.

This guide focuses on the dedicated PCG toolset you can access through the MCP server. These tools are designed to manipulate [Procedural Content Generation (PCG)](https://dev.epicgames.com/documentation/unreal-engine/procedural-content-generation-framework-in-unreal-engine?application_version=5.8) systems and graphs directly using LLM interaction. PCG workflows involve complex graph structures, procedural logic, and attribute-driven data flow, it is important to follow specific practices.

This document summarizes recommended workflows and practical usage patterns gathered from day-to-day production use.

## Prerequisites

Enable the **Unreal MCP** plugin and start the MCP server. The plugin is experimental and disabled by default, and the server doesn't start on its own. To start it, enter `ModelContextProtocol.StartServer` in the console, launch the editor with `-ModelContextProtocolStartServer`, or enable **Auto Start Server** under **Editor Preferences > General > Model Context Protocol**.

The server listens at http://127.0.0.1:8000/mcp by default. To connect your LLM client, enter `ModelContextProtocol.GenerateClientConfig` followed by your client's name, such as ClaudeCode or Cursor, to write its configuration file. For more information, see [Unreal MCP](https://dev.epicgames.com/documentation/unreal-engine/unreal-mcp-in-unreal-editor?application_version=5.8).

With the server running, enable the **PCG Toolset** plugin and ask your LLM to read the **PCG graph generation skill**. Your LLM discovers the toolset on its own; the skill gives it the foundational understanding it needs to work with PCG graphs reliably.

Reading the skill is a mandatory part of session setup. Without it, the LLM will often:

- Misunderstand PCG concepts
- Overcomplicate solutions
- Misuse nodes or parameters
- Produce unreliable graph logic

Skills are assets in your project, and your LLM reads them through the MCP server. Ask it directly, for example: “List the available skills, then read Skill\_PCGGraphGeneration.”

To hide or allow specific skills, use **Agent Skill Blocked Names** and **Agent Skill Allowed Names** under **Editor Preferences > Plugins > Toolset Registry**.

## Skill\_PCGGraphGeneration

The primary skill for tasks that involve generating content through repeatable rules or spatial computation, such as scattering vegetation, populating city blocks, or building road networks. It knows the full library of primitive subgraphs, the most common native nodes, and the example graphs, and how to wire them together correctly. For less common nodes, the LLM can look up a node's pins and parameters as it works.

Use this skill when the task can be expressed as a system or a pattern, not a one-off placement.

## Key Principles

The LLM performs best when:

- It is properly grounded in context.
- It has analyzed existing examples.
- It is given explicit context.
- It is kept within well-defined tasks.
- It is iterated through tight feedback loops.
- It is encouraged to reuse and adapt existing solutions whenever possible.

## Recommended Workflow

The most effective LLM workflows in Unreal Engine are:

- Collaborative between you and your LLM
- Reference-driven
- Iterative

When using the Unreal MCP server with the PCG toolset it is recommended to use the following workflow:

1. Load the [Unreal MCP](https://dev.epicgames.com/documentation/unreal-engine/API/PluginIndex/ModelContextProtocol?application_version=5.8) server.
2. Enable the PCG toolset by going to **Edit > Plugins** and enabling the **PCGToolset plugin**. The MCP server picks it up automatically.
3. Ask your LLM to read the PCG graph generation skill.
4. Identify relevant example graphs.
5. Select relevant assets or actors manually in the **Content Browser**.
6. Ask your LLM to review references before planning.
7. Ask for a plan or graph review before execution.
8. Execute incrementally to provide oversight.
9. Supervise and course-correct actively during execution.

## Setting up Context

### Use Existing PCG Example Graphs

Reference-driven workflows consistently produce the most reliable results.

One of the most effective ways to improve LLM output quality in PCG workflows is to explicitly reference existing example graphs.

This includes:

- Example graphs provided in the PCG plugin
- Internal project example graphs
- Existing production-ready graphs
- Reference implementations created by experienced users

These graphs should be treated as operational ground truth for the LLM.

Without references, the model may:

- Overcomplicate solutions
- Misuse nodes or parameters
- Build unreliable graph logic
- Ignore established workflow conventions

For complex tasks, encourage the model to:

- Inspect existing examples first
- Reuse established patterns
- Follow existing graph conventions
- Compare proposed solutions against working implementations

The examples your LLM is pointed to come from the **PCG Primitives** plugin, in E**ngine > Plugins > PCG Primitives Content > Examples**, organized by theme such as Basics, Buildings, City, Forest, and Road.

To add your own folders, go to **Project Settings > Plugins > PCG Toolset** and edit **Example Graph Directories**. The PCG plugin's own **SampleContent** folder has more examples you can point your LLM to directly.

```json
{
  "type": "callout",
  "callout_type": "info",
  "blocks": [
    {
      "type": "paragraph",
      "content": "Even though this guidance already exists inside the PCG graph generation skill, models may still overlook references and attempt to build solutions from first principles. Reinforcing the importance of references during the session significantly improves consistency and accuracy.",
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

### Adapt Existing Patterns

In many cases, it is more effective to reuse or duplicate an existing graph than to build a new one from scratch.

A good general workflow is:

- Reuse an existing graph if it already solves the problem.
- Duplicate and modify a graph if it is close to the desired result.
- Only create a new graph when no suitable reference exists.

This approach preserves proven methods and graph structures while reducing ambiguity. This avoids unnecessary node creation and can significantly reduce context window usage.

### Prompt Examples

“Look for an example graph that performs a similar operation.”

“Use the existing PCG examples as reference before modifying the graph.”

“Find how this node is used in the plugin examples.”

“Match the conventions used in the existing project graphs.”

“Review relevant examples before proposing a solution.”

## Use Explicit Context

Direct user-provided context is faster and more reliable than autonomous discovery. When interacting with assets or actors, give the LLM explicit context instead of asking it to discover content on its own.

It is recommended to use the following steps:

- Select assets directly in the Content Browser.
- Select actors directly in the Level Editor.
- Issue the request or action.

This approach is typically faster, more reliable, and less expensive in terms of context and execution cost.

Without explicit context, the LLM has to discover content by calling many read tools in sequence, which slows down the interaction, increases token usage, and adds unnecessary steps. With a selection in place, it reads your selected assets and actors directly through the Editor Toolset, so make sure the **EditorToolset** plugin is enabled.

### Semantic Search

Semantic Search is an AI-driven information retrieval technique that attempts to understand the contextual meaning and intent behind your search. The MCP workflow can also use semantic asset search across your project. To set it up, enable the **Semantic Search** and **Semantic Search Toolset** plugins, add the API key for your embedding provider under **Editor Preferences > Plugins > Semantic Search**, and index your assets with the **AI** toggle in the Content Browser. Blueprints, Static Meshes, Skeletal Meshes, Textures, Materials, and Material Instances are indexed.

While the LLM can use semantic search autonomously, it is often faster and more user-friendly for the user to perform the search directly in the Content Browser before interacting with selected assets.

```json
{
  "type": "callout",
  "callout_type": "note",
  "blocks": [
    {
      "type": "paragraph",
      "content": "The Semantic Search plugins ship with Unreal Engine 5.8 and later, but they are experimental and disabled by default. You need an API key for an OpenAI-compatible embedding service and an indexing pass before searches return results.",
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

## Plan Execution

Planning and reviewing the execution steps can improve reliability for complex workflows. For involved operations, ask the LLM to explain or review its approach before execution.

This method is useful for:

- Large graph edits
- Multi-step workflows
- Attribute manipulation
- Experimental setups

For these types of requests, it is beneficial to explicitly ask the model what references, examples, or existing graphs it intends to inspect before acting. Encourage the model to base its plan on existing examples whenever possible.

### Prompt Example

“Review the graph before acting.”

“Explain the intended approach first.”

“Provide a step-by-step plan.”

“List the nodes you intend to modify.”

“Base the solution on an existing example graph if possible.”

“What examples or references are you planning to use?”

## Monitor Execution

LLM-driven workflows should be treated as supervised collaborations between you and your LLM, rather than fully autonomous execution.

During execution, it is recommended to do the following:

- Monitor actions as they happen
- Interrupt incorrect approaches early
- Reorient the model with references or examples
- Provide concrete corrections

If execution produces errors or unexpected results, review the issue with the model before proceeding with additional automated modifications.

Shorter feedback loops are more efficient than allowing the model to fully complete an incorrect approach.

## Expensive Operations

Some PCG operations can become expensive through the MCP interface, in terms of execution time and context usage. For example:

- Large graph analysis
- Multiple graph analysis
- Large dataset inspection
- Broad asset analysis

Most PCG tools return their full result, so keep requests narrow: ask about one graph at a time, and when inspecting point data, ask for a specific attribute and a range of points.

## Dataview

Inspecting PCG attributes means analyzing generated PCG point data and associated attributes, similar to reading a large procedural spreadsheet.

The LLM cannot inspect PCG attributes directly on its own. For attribute inspection, it uses the **Data View** tool, which returns the output data of one node from the last time the graph ran. The first request only turns inspection on, so the LLM needs to run the graph again before data is available. To keep the response small, ask for a specific attribute or a range of points. Nodes that run more than once, such as nodes inside loops, aren't supported yet.

Even though Dataview is part of the PCG toolset, it can still be beneficial to explicitly mention it when prompting, as the model may not always select it automatically.

### Prompt Examples

“Use Data View for the attribute inspection.”

“Inspect the PCG points through Data View.”

“Use Data View to analyze the generated attributes.”

## Additional Skills

The PCG toolset includes more skills that extend the PCG workflow. Your LLM can list them on its own, but it helps to ask it to read a specific one when you know it applies.

### Skill\_PCGShapeGrammarDefinition

Use this skill when the output requires a [composed, rule-driven sequence](https://dev.epicgames.com/documentation/unreal-engine/using-shape-grammar-with-pcg-in-unreal-engine?application_version=5.8) of modules that fit together like puzzle pieces along a path. This includes content such as building facades, corridor modules, street furniture arrangements, or any linear sequence that follows grammar rules.

### Skill\_PCGMeshPartition

Use this skill when your project uses [Mesh Terrain](https://dev.epicgames.com/documentation/unreal-engine/mesh-terrain-in-unreal-engine?application_version=5.8) (Mesh Partition) as its landscape system and you need to use it with PCG. It explains to the LLM how the terrain modification layers are ordered, how material weight channels work, and how to author PCG graphs that correctly write to the terrain without breaking the priority system.

### Skill\_PCGInstancingOnMeshActor

Use this skill when you want to cover a mesh with detail, such as sci-fi greebles, surface clutter, and micro-props scattered across an object's surface. It guides the LLM through the Scatter\_points\_onto\_Mesh\_Actor graph template, which uses Poisson sampling, and warns it about generating millions of points on a large or heavily scaled mesh.

### Skill\_PCGBiomeCore

Use this skill when you're [creating a biome system from scratch](https://dev.epicgames.com/documentation/unreal-engine/procedural-content-generation-pcg-biome-core-and-sample-plugins-in-unreal-engine?application_version=5.8) and want to define what assets spawn where based on landscape rules, priority zones, and density filters. It walks through the full asset creation chain (definition, assets, generator, filter) and placement in the world, with guardrails for the most common silent failures that cause nothing to spawn. The P**CG Biome Core** plugin must be enabled.

### Skill\_PCGBiomeCoreRefinement

Use this skill when a biome you already set up isn't behaving: nothing spawns, you get zero points, or only part of the area generates. It gives the LLM a step-by-step checklist for finding the cause.

### Skill\_PCGAssetZoo

Use this skill when you want to line up a set of assets for review, such as a grid of meshes with frames. It uses the Asset\_grid\_with\_Frame graph template.

### Skill\_InstantLevelOperations

Use this skill for quick, one-off batch operations in the level that don't need a graph of their own, such as scattering or aligning a selection. The LLM runs an instant graph and moves on.
