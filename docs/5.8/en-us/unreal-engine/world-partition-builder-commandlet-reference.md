# World Partition Builder Commandlet Reference

> Source: https://dev.epicgames.com/documentation/en-us/unreal-engine/world-partition-builder-commandlet-reference

> Application Version: 5.8

[World Partition](https://dev.epicgames.com/documentation/unreal-engine/world-partition-in-unreal-engine?application_version=5.8) introduces a builder commandlet framework through the **UWorldPartitionBuilderCommandlet** function and the **UWorldPartitionBuilder** base class. A **builder** is a class that performs one batch process on a World Partition level, such as generating H[ierarchical Levels of Detail (HLODs)](https://dev.epicgames.com/documentation/unreal-engine/world-partition-hierarchical-level-of-detail-in-unreal-engine?application_version=5.8), rebuilding navigation data, baking the editor minimap, or resaving a large number of actors. The commandlet loads the level, runs the selected builder, and saves or submits the result.

You can use these commandlets to automate batch processes and to generate or modify data in World Partition levels at scale, typically from a build farm or script. Depending on the builder, the commandlet loads the world one region at a time, so you do not have to load large worlds all at once.

## Using the Builder Commandlet

Unreal Engine ships with 15 builders and all the builders run using the same commandlet with the following format:

```json
{
  "type": "code_snippet",
  "description": "",
  "snippet_type": "command_line",
  "title": "",
  "code_preview": "UnrealEditor.exe &lt;Project&gt; &lt;Target&gt; -run=WorldPartitionBuilderCommandlet -Builder=&lt;BuilderClassName&gt; [-AllowCommandletRendering] [-SCCProvider=&lt;Provider&gt;] [-AutoSubmit] [builder arguments]",
  "lines_of_code": 1,
  "id": 234675,
  "url_signature": "eyJzbmlwcGV0X2lkIjoyMzQ2NzUsInVybF9leHBpcmVzX2F0IjoiMjAyNi0xMi0wNlQwMjozMDozMCswMDowMCJ9--145d4bb8c61ea719333afefb244399a932b7709157a7bc5b387184179cdbe41d",
  "settings": {
    "is_hidden": false
  }
}
```

**Project** is the path to your `.uproject` file, or the project name when the project is next to the engine.

**Target** selects the levels to process. It can be one of the following:

- A single map name or package path, such as `OpenWorldTest` or `/Game/ThirdPersonBP/Maps/OpenWorldTest`.
- A comma-separated list of maps, such as `MapA,MapB`.
- A content directory, such as `/Game/Maps`. The commandlet processes every map package under it.
- A Collection path. The commandlet processes every map in the Collection and its child Collections.
- `*` for every map in the project, or `*,N` to skip the first N maps of the alphabetically sorted list and resume an interrupted run.

The commandlet processes each map one after the other. If a map fails, the commandlet logs a warning and continues with the remaining maps, then exits with a non-zero exit code.

The following arguments apply to every builder. Arguments that are specific to a builder are listed below in that builder's section.

| Argument | Description |
| --- | --- |
| `-Builder` | Required. The class name of the builder to run, such as `-Builder=WorldPartitionHLODsBuilder`. |
| `-AllowCommandletRendering` | Initializes the rendering subsystem. Required by builders that render, such as the HLODs (when building geometry), MiniMap, Landscape, Static Lighting, Virtual Heightfield Mesh, and Runtime Virtual Texture (RVT) builders. The run fails if this argument is missing. |
| `-SCCProvider` | Specifies which revision control provider to use, such as `-SCCProvider=Perforce`. To run without revision control, specify `-SCCProvider=None`. |
| `-AutoSubmit` | Submits the files modified by the builder to revision control in a single changelist at the end of a successful run. Requires an enabled revision control provider. Without one, the commandlet logs an error and exits. The commandlet submits only the files that the builder reports as modified. |
| `-AutoSubmitTags` | Text appended to the description of the changelist created by `-AutoSubmit`. |
| `-Verbose` | Writes verbose output to the log. |
| `-Log` | Writes the log to a specific file, such as `-log=Build.log`. This is a standard engine argument. |
| `-Unattended` | Runs without initializing the editor user interface or showing dialogs. This is a standard engine argument. |

The commandlet also saves the builder settings per map in an `.ini` file next to the map package. It loads the file before the builder runs and writes it back when the run succeeds.

## Running the Builder Commandlet

You can run the commandlet from the command line or from inside the editor.

### From the Command Line

To run a builder from the command line, follow these steps:

1. Open a command prompt.
2. Navigate to the `Binaries\Win64` folder of your engine installation, for example `C:\Program Files\Epic Games\UE_5.8\Engine\Binaries\Win64`.
3. Run `UnrealEditor.exe` with your project, the target level, `-run=WorldPartitionBuilderCommandlet`, and the builder to use.

For example, the following command generates the HLODs of the OpenWorldTest level:

```json
{
  "type": "code_snippet",
  "description": "",
  "snippet_type": "command_line",
  "title": "",
  "code_preview": "UnrealEditor.exe &quot;C:\\Users\\user.name\\Documents\\Unreal Projects\\MyProject\\MyProject.uproject&quot; &quot;/Game/ThirdPersonBP/Maps/OpenWorldTest&quot; -run=WorldPartitionBuilderCommandlet -AllowCommandletRendering -Builder=WorldPartitionHLODsBuilder",
  "lines_of_code": 1,
  "id": 234676,
  "url_signature": "eyJzbmlwcGV0X2lkIjoyMzQ2NzYsInVybF9leHBpcmVzX2F0IjoiMjAyNi0xMi0wNlQwMjozMDozMCswMDowMCJ9--b5ad4c572b0ec075319c91e1009a377c617f3bd4e274ed331c3143e75b4360bf",
  "settings": {
    "is_hidden": false
  }
}
```

Add `-SCCProvider=None` to run without revision control, or `-SCCProvider=Perforce -AutoSubmit` to submit the modified files when the run succeeds. The commandlet writes its progress to the log. Add `-log=<FileName>` to write the log to a specific file.

### From the Editor

You can start the following builders from the editor without a command prompt:

- **Build > World Partition > Build HLODs**, **Build HLODs (Selected Actors)**, and **Build World Partition Editor Minimap** launch the commandlet as a separate hidden process with the `-Unattended` and `-RunningFromUnrealEd` arguments and write its log to a file in your project's `Saved` folder. If the build fails, the **Output Log** points to that file.
- **Build > Build Landscape**, **Build Landscape Spline Meshes**, and **Build Streaming Runtime Virtual Textures** run the Landscape, Landscape Spline Meshes, and RVT builders.
- **Build > Gameplay > Build Smart Object Collections** runs the Smart Object Collection builder when the Smart Objects plugin is enabled.
- The console variable `ai.nav.bNavmeshAllowPartitionedBuildingFromEditor` turns on building partitioned navigation data from the editor. This feature is experimental.

## Available Builders

Unreal Engine ships with the following builders. The table below notes how each builder loads the world (region by region, the entire world at once, or in a way specific to the builder) and whether it needs the `-AllowCommandletRendering` argument.

| Builder | Description |
| --- | --- |
| `WorldPartitionHLODsBuilder` | Generates HLOD Actors. Loads: Custom. Needs rendering only when it builds HLOD geometry. |
| `WorldPartitionMiniMapBuilder` | Generates the World Partition Editor minimap. Loads: Iterative (2D). Needs rendering. |
| `WorldPartitionNavigationDataBuilder` | Rebuilds the navigation mesh. Loads: Iterative (2D). |
| `WorldPartitionLandscapeBuilder` | Builds landscape data (grass maps, physical materials, Nanite data, dirty height and weight maps). Loads: Entire World. Needs rendering. |
| `WorldPartitionLandscapeSplineMeshesBuilder` | Rebuilds and repartitions landscape spline meshes. Loads: Custom. |
| `WorldPartitionFoliageBuilder` | Changes the Instanced Foliage Grid Size in a level. Loads: Custom. |
| `WorldPartitionStaticLightingBuilder` | Builds static lighting for a World Partition level. Also works on non-World Partition levels. Loads: Entire World. Needs rendering. |
| `WorldPartitionRuntimeVirtualTextureBuilder` | Rebuilds the streaming textures of runtime virtual textures. Loads: Custom. Needs rendering. |
| `WorldPartitionResaveActorsBuilder` | Resaves actors. Also works on non-World Partition levels that use One File Per Actor. Loads: Custom. |
| `WorldPartitionRenameDuplicateBuilder` | Renames or duplicates a level. Loads: Custom. |
| `WorldPartitionSmartObjectCollectionBuilder` | Rebuilds the Smart Object collection. Uses the Smart Objects plugin. Loads: Iterative (3D, 512 m cells). |
| `PCGWorldPartitionBuilder` | Generates PCG components. Uses the Procedural Content Generation (PCG) plugin. Loads: Entire World, or Iterative with `-IterativeCellLoading`. |
| `WorldPartitionMeshPartitionBuilder` | Mesh Partition plugin. Builds Mesh Partition data. Needs rendering. |
| `WorldPartitionVirtualHeightfieldMeshBuilder` | Virtual Heightfield Mesh plugin. Builds Virtual Heightfield Mesh data. Loads: Entire World. Needs rendering. |
| `GameFeatureActionConvertContentBundleWorldPartitionBuilder` | Converts Content Bundles to External Data Layers. Uses the Game Features plugin. Loads: Custom. |

## World Partition HLODs Builder

The **World Partition HLODs Builder** generates HLODs. It creates the HLOD actors for your World Partition cells according to the generation settings you specified in your **HLOD Layers**, then builds their geometry. With no step argument, the builder sets up the HLOD actors and then builds them. `-AllowCommandletRendering` is required whenever the builder builds HLOD geometry.

```json
{
  "type": "code_snippet",
  "description": "",
  "snippet_type": "command_line",
  "title": "",
  "code_preview": "UnrealEditor.exe &quot;C:\\Users\\user.name\\Documents\\Unreal Projects\\MyProject\\MyProject.uproject&quot; &quot;/Game/ThirdPersonBP/Maps/OpenWorldTest&quot; -run=WorldPartitionBuilderCommandlet -AllowCommandletRendering -Builder=WorldPartitionHLODsBuilder",
  "lines_of_code": 1,
  "id": 234677,
  "url_signature": "eyJzbmlwcGV0X2lkIjoyMzQ2NzcsInVybF9leHBpcmVzX2F0IjoiMjAyNi0xMi0wNlQwMjozMDozMCswMDowMCJ9--380e309db9ca4b64ab6c1a0a3869b1b2bd79bd35385ae4a041b3248c57919881",
  "settings": {
    "is_hidden": false
  }
}
```

This builder takes the following arguments:

| Optional Argument | Description |
| --- | --- |
| `-SetupHLODs` | Sets up the HLOD actors for the World Partition cells but does not build their geometry. Can update, delete, or create HLOD actors. Does not need `-AllowCommandletRendering`. |
| `-BuildHLODs` | Builds the geometry of the existing HLOD actors that the HLOD rebuild policy considers out of date. |
| `-RebuildHLODs` | Builds the geometry of all existing HLOD Actors, ignoring the rebuild policy. |
| `-DeleteHLODs` | Deletes all HLOD actors from the level. |
| `-BuildHLODLayer` | Builds only the HLOD actors generated by the named HLOD Layer, such as `-BuildHLODLayer=HLODLayer_Buildings`. Subject to the rebuild policy. |
| `-BuildSingleHLOD` | Builds the single HLOD actor with the given label. Always rebuilds it. |
| `-ReportOnly` | Reports what the builder would do without saving any changes. |
| `-DumpStats` | Prints statistics about all the HLOD actors in the level. |
| `-DistributedBuild` | Runs the build step across several machines. To run a distributed build, follow these steps: 1. Run `-SetupHLODs`. 2. On each machine, run `-BuildHLODs -DistributedBuild` with `-BuildManifest=<Path>`, `-BuilderIdx=<N>`, and `-BuilderCount=<Total>`. 3. Run `-FinalizeHLODs` to gather the results and optionally submit them. Use `-ResumeBuild=<Index>` to resume an interrupted build. |
| `-ReuseParentBranchHLODs` | Reuses the HLODs already built in a parent branch instead of rebuilding them. |

For more information about using HLODs in World Partition, see the [World Partition - Hierarchical Level of Detail documentation](https://dev.epicgames.com/documentation/unreal-engine/world-partition-hierarchical-level-of-detail-in-unreal-engine?application_version=5.8).

## World Partition MiniMap Builder

The **World Partition MiniMap Builder** generates or updates the minimap that appears in the **World Partition Editor** window. The builder captures the minimap from the **WorldPartitionMiniMap** actor. The options you select in the actor's **Details** panel controls the result. The minimap is stored as a virtual texture. If the texture is too big for the project, **Map Check** reports that the minimap cannot be rendered and asks you to reduce its size or turn on **Virtual Texture Support**.

```json
{
  "type": "code_snippet",
  "description": "",
  "snippet_type": "command_line",
  "title": "",
  "code_preview": "UnrealEditor.exe &quot;C:\\Users\\user.name\\Documents\\Unreal Projects\\MyProject\\MyProject.uproject&quot; &quot;/Game/ThirdPersonBP/Maps/OpenWorldTest&quot; -run=WorldPartitionBuilderCommandlet -AllowCommandletRendering -Builder=WorldPartitionMiniMapBuilder",
  "lines_of_code": 1,
  "id": 234678,
  "url_signature": "eyJzbmlwcGV0X2lkIjoyMzQ2NzgsInVybF9leHBpcmVzX2F0IjoiMjAyNi0xMi0wNlQwMjozMDozMCswMDowMCJ9--f81f5c5c34d29f5d9b1c9629ecfcff32d75e540526bfcf36ba1db9998e41d95d",
  "settings": {
    "is_hidden": false
  }
}
```

This builder takes the following arguments:

| Optional Argument | Description |
| --- | --- |
| `-DebugCapture` | Writes the captured tiles as bitmaps to your project's `Intermediate` folder for debugging. |

## World Partition Navigation Data Builder

The **World Partition Navigation Data Builder** rebuilds the navigation mesh in your World Partition level. It requires a navigation mesh that is set up for World Partition and rebuilds the navigation data chunk actors in the level, loading the world in 2D regions. The builder takes the size of the regions it loads from the **Navigation Data Builder Loading Cell Size** setting in **World Settings**, and loads the Data Layers listed in **Base Navmesh Data Layers** during the build.

```json
{
  "type": "code_snippet",
  "description": "",
  "snippet_type": "command_line",
  "title": "",
  "code_preview": "UnrealEditor.exe &quot;C:\\Users\\user.name\\Documents\\Unreal Projects\\MyProject\\MyProject.uproject&quot; &quot;/Game/ThirdPersonBP/Maps/OpenWorldTest&quot; -run=WorldPartitionBuilderCommandlet -Builder=WorldPartitionNavigationDataBuilder -SCCProvider=None",
  "lines_of_code": 1,
  "id": 234679,
  "url_signature": "eyJzbmlwcGV0X2lkIjoyMzQ2NzksInVybF9leHBpcmVzX2F0IjoiMjAyNi0xMi0wNlQwMjozMDozMCswMDowMCJ9--8be4cee0b0a020990e68732daa13d303eee26ed6753881cf14f7ac4db126c39b",
  "settings": {
    "is_hidden": false
  }
}
```

This builder takes the following arguments:

| Optional Argument | Description |
| --- | --- |
| `-CleanPackages` | Deletes all navigation data packages instead of building them. |

## World Partition Landscape Builder

The **World Partition Landscape Builder** builds all data related to the landscape of a level:

- Grass maps
- Physical materials
- Nanite data
- Dirty height and weight maps

It loads the entire world and needs rendering for the Nanite build. The builder is also available using the **Build Landscape** option on the **Build** menu.

```json
{
  "type": "code_snippet",
  "description": "",
  "snippet_type": "command_line",
  "title": "",
  "code_preview": "UnrealEditor.exe &quot;C:\\Users\\user.name\\Documents\\Unreal Projects\\MyProject\\MyProject.uproject&quot; &quot;/Game/ThirdPersonBP/Maps/OpenWorldTest&quot; -run=WorldPartitionBuilderCommandlet -SCCProvider=Perforce -Builder=WorldPartitionLandscapeBuilder -AllowCommandletRendering",
  "lines_of_code": 1,
  "id": 234680,
  "url_signature": "eyJzbmlwcGV0X2lkIjoyMzQ2ODAsInVybF9leHBpcmVzX2F0IjoiMjAyNi0xMi0wNlQwMjozMDozMCswMDowMCJ9--929a8e8eff3b100484afc058dfe85e3d258855f5787f01a3169b11b00adf50f9",
  "settings": {
    "is_hidden": false
  }
}
```

This builder takes the following arguments:

| Optional Argument | Description |
| --- | --- |
| `-IterativeCellSize` | Overrides the size of the builder’s cells in cm. For example, `-IterativeCellSize=51200`. |

## World Partition Landscape Spline Meshes Builder

The **World Partition Landscape Spline Meshes Builder** rebuilds the landscape spline meshes of a level and repartitions the actors that hold them into a new grid size. The same build is available from the **Build Landscape Spline Meshes** option on the **Build** menu.

```json
{
  "type": "code_snippet",
  "description": "",
  "snippet_type": "command_line",
  "title": "",
  "code_preview": "UnrealEditor.exe &quot;C:\\Users\\user.name\\Documents\\Unreal Projects\\MyProject\\MyProject.uproject&quot; &quot;/Game/ThirdPersonBP/Maps/OpenWorldTest&quot; -run=WorldPartitionBuilderCommandlet -SCCProvider=Perforce -Builder=WorldPartitionLandscapeSplineMeshesBuilder -NewGridSize=51200",
  "lines_of_code": 1,
  "id": 234681,
  "url_signature": "eyJzbmlwcGV0X2lkIjoyMzQ2ODEsInVybF9leHBpcmVzX2F0IjoiMjAyNi0xMi0wNlQwMjozMDozMCswMDowMCJ9--392df046c07809426f0d8063a3e899619dde63135ba481e6bee30c2747d1352d",
  "settings": {
    "is_hidden": false
  }
}
```

This builder takes the following arguments:

| Optional Argument | Description |
| --- | --- |
| `-NewGridSize` | Sets a new grid size for the landscape spline mesh actors, in cm. |

## World Partition Foliage Builder

In a World Partition map, the default **Instanced Foliage Grid Size** for Foliage Instances is 256 meters (25,600 cm, set in **Editor Preferences > World Partition**). The **World Partition Foliage Builder** changes the Instanced Foliage Grid Size of an existing World Partition level. It repartitions the Instanced Foliage Actors one source actor at a time, and does nothing if the level already uses the requested grid size.

```json
{
  "type": "code_snippet",
  "description": "",
  "snippet_type": "command_line",
  "title": "",
  "code_preview": "UnrealEditor.exe &quot;C:\\Users\\user.name\\Documents\\Unreal Projects\\MyProject\\MyProject.uproject&quot; &quot;/Game/ThirdPersonBP/Maps/OpenWorldTest&quot; -run=WorldPartitionBuilderCommandlet -Builder=WorldPartitionFoliageBuilder -NewGridSize=51200",
  "lines_of_code": 1,
  "id": 234682,
  "url_signature": "eyJzbmlwcGV0X2lkIjoyMzQ2ODIsInVybF9leHBpcmVzX2F0IjoiMjAyNi0xMi0wNlQwMjozMDozMCswMDowMCJ9--8ca4863607c31915998afe0a34d3010a5d4c65a3ec908c97c3eb4c2f6d74a288",
  "settings": {
    "is_hidden": false
  }
}
```

This builder takes the following arguments:

| Argument | Description |
| --- | --- |
| `-NewGridSize` | Sets a new Instanced Foliage Grid Size in cm. Required and cannot be combined with `-Repair`. |
| `-Repair` | Renames the Instanced Foliage Actors of the level to their canonical names and merges duplicates. Cannot be combined with `-NewGridSize`. |

For more information on using Foliage Mode with World Partition, see the [Foliage Mode](https://dev.epicgames.com/documentation/unreal-engine/foliage-mode-in-unreal-engine?application_version=5.8) documentation.

## World Partition Static Lighting Builder

The **World Partition Static Lighting Builder** builds static lighting for a World Partition level, loading the entire world, and can save or submit the resulting built data.

```json
{
  "type": "code_snippet",
  "description": "",
  "snippet_type": "command_line",
  "title": "",
  "code_preview": "UnrealEditor.exe &quot;C:\\Users\\user.name\\Documents\\Unreal Projects\\MyProject\\MyProject.uproject&quot; &quot;/Game/ThirdPersonBP/Maps/OpenWorldTest&quot; -run=WorldPartitionBuilderCommandlet -AllowCommandletRendering -Builder=WorldPartitionStaticLightingBuilder -Build -SinglePass",
  "lines_of_code": 1,
  "id": 234683,
  "url_signature": "eyJzbmlwcGV0X2lkIjoyMzQ2ODMsInVybF9leHBpcmVzX2F0IjoiMjAyNi0xMi0wNlQwMjozMDozMCswMDowMCJ9--1d64ac842a1a3057a308243d734d44e40823cd24710fd234f784dfca8f2fe13b",
  "settings": {
    "is_hidden": false
  }
}
```

This builder takes the following arguments:

| Optional Argument | Description |
| --- | --- |
| `-Build` | Builds the static lighting and finalizes the result. |
| `-Finalize` | Finalizes a previous build without building again. |
| `-Delete` | Deletes the built lighting data of the level. |
| `-Submit` | Submits the built data to revision control. |
| `-BuildVLMOnly` | Builds only the Volumetric Lightmap (VLM). |
| `-SinglePass` | Builds the whole level in one pass instead of iteratively. |
| `-SaveAllDirtyPackages` | Saves every package the build dirtied, not only the lighting data. |
| `-QualityLevel` | Sets the lighting quality level to build, such as `-QualityLevel=Production`. |
| `-MappingDirectory` | Sets the directory used for the lightmap mapping data. |

## World Partition RVT Builder

The **World Partition RVT Builder** finds all of the runtime virtual texture components in your level, and for any that have an associated **Streaming Texture** asset, it rebuilds the asset. Those assets are baked low-resolution versions of the runtime virtual textures, used to render in the distance to improve performance. The builder also works on levels that do not use World Partition. The same build is available from the **Build Streaming Runtime Virtual Textures** option on the **Build** menu.

```json
{
  "type": "code_snippet",
  "description": "",
  "snippet_type": "command_line",
  "title": "",
  "code_preview": "UnrealEditor.exe &quot;C:\\Users\\user.name\\Documents\\Unreal Projects\\MyProject\\MyProject.uproject&quot; &quot;/Game/ThirdPersonBP/Maps/OpenWorldTest&quot; -run=WorldPartitionBuilderCommandlet -Builder=WorldPartitionRuntimeVirtualTextureBuilder -AllowCommandletRendering",
  "lines_of_code": 1,
  "id": 234684,
  "url_signature": "eyJzbmlwcGV0X2lkIjoyMzQ2ODQsInVybF9leHBpcmVzX2F0IjoiMjAyNi0xMi0wNlQwMjozMDozMCswMDowMCJ9--493349f0723ca0e5b8ada51181a38359985aed6cd506d86fbb079ead746e6e01",
  "settings": {
    "is_hidden": false
  }
}
```

For more information on using streaming runtime virtual textures, see [Runtime Virtual Texturing](https://dev.epicgames.com/documentation/unreal-engine/runtime-virtual-texturing-in-unreal-engine?application_version=5.8).

## World Partition Resave Actors Builder

The **World Partition Resave Actors Builder** resaves all the actors in a World Partition level, or of any level that uses One File Per Actor. It also supports filters to resave only a subset of actors. For example, when you run the example below the builder resaves all of the actor packages in the OpenWorldTest level.

```json
{
  "type": "code_snippet",
  "description": "",
  "snippet_type": "command_line",
  "title": "",
  "code_preview": "UnrealEditor.exe &quot;C:\\Users\\user.name\\Documents\\Unreal Projects\\MyProject\\MyProject.uproject&quot; &quot;/Game/ThirdPersonBP/Maps/OpenWorldTest&quot; -run=WorldPartitionBuilderCommandlet -SCCProvider=None -Builder=WorldPartitionResaveActorsBuilder",
  "lines_of_code": 1,
  "id": 234685,
  "url_signature": "eyJzbmlwcGV0X2lkIjoyMzQ2ODUsInVybF9leHBpcmVzX2F0IjoiMjAyNi0xMi0wNlQwMjozMDozMCswMDowMCJ9--8ada5949d77c9c0cbb002a4f793a26fb1aa3b3d1bdd18955579ded5c72d1a592",
  "settings": {
    "is_hidden": false
  }
}
```

You can use the `-ActorClassName` argument to resave only a subset of actors. For example, adding `-ActorClassName=StaticMeshActor` resaves only the static meshes in the level. The value can be a native class name, a Blueprint class path, or a Blueprint class in the form `Package.Name_C`.

This builder takes the following arguments:

| Optional Argument | Description |
| --- | --- |
| `-ActorClassName` | Resaves only actors of the given class and its subclasses. |
| `-ActorClassesFromFile` | Resaves only actors whose classes are listed in the given text file. |
| `-ActorTags` | Resaves only actors that have one of the given tags, such as `-ActorTags=(Tag1,Tag2)`. |
| `-ActorProperties` | Resaves only actors whose properties have the given values, such as `-ActorProperties=((Property1,Value1),(Property2,Value2))`. |
| `-ReportOnly` | Reports the actors that would be resaved without saving anything. |
| `-ResaveDirtyActorDescsOnly` | Resaves only the actors whose actor descriptors are out of date. |
| `-DiffDirtyActorDescs` | Logs the differences between the saved and the current actor descriptors. |
| `-SwitchActorPackagingSchemeToReduced` | Converts the external actor packages of the Level to the reduced packaging scheme. Cannot be combined with the class filter. |
| `-EnableActorFolders` | Toggles on Actor Folder Objects for the level. Cannot be combined with `-ResaveDirtyActorDescsOnly`. |
| `-ResaveBlueprints` | Resaves the Blueprint assets referenced by the actors. |

## World Partition Rename Duplicate Builder

The **World Partition Rename Duplicate Builder** automates the process of renaming or duplicating an existing World Partition level and the actors of its main container. The builder does not duplicate actors that come from other containers, such as Level Instances, and logs a warning for them. The example below creates a duplicate of the OpenWorldTest Level named NewPackage and leaves the original level untouched.

```json
{
  "type": "code_snippet",
  "description": "",
  "snippet_type": "command_line",
  "title": "",
  "code_preview": "UnrealEditor.exe &quot;C:\\Users\\user.name\\Documents\\Unreal Projects\\MyProject\\MyProject.uproject&quot; &quot;/Game/ThirdPersonBP/Maps/OpenWorldTest&quot; -run=WorldPartitionBuilderCommandlet -SCCProvider=None -Builder=WorldPartitionRenameDuplicateBuilder -NewPackage=/Game/ThirdPersonBP/Maps/NewPackage",
  "lines_of_code": 1,
  "id": 234686,
  "url_signature": "eyJzbmlwcGV0X2lkIjoyMzQ2ODYsInVybF9leHBpcmVzX2F0IjoiMjAyNi0xMi0wNlQwMjozMDozMCswMDowMCJ9--4a9bc92e154099d1d9fba6758687e9f5febc96d58851c553a0a671b2c5327c60",
  "settings": {
    "is_hidden": false
  }
}
```

This builder takes the following arguments:

| Argument | Description |
| --- | --- |
| `-NewPackage` | Required. The package path of the renamed or duplicated level. |
| `-Rename` | Renames the level instead of duplicating it. The builder deletes the source map, its external actor packages, and its built data package, and leaves a redirector at the old path so existing references still resolve. |

## World Partition Smart Object Collection Builder

The **World Partition Smart Object Collection Builder** rebuilds the smart object collection from all the smart object components in your World Partition level. It loads the level in 3D regions of 512 meters. You can start the same builder from the editor with **Build > Gameplay > Build Smart Object Collections**. When you run the example below, the builder rebuilds the Smart Object collection of the OpenWorldTest level.

```json
{
  "type": "code_snippet",
  "description": "",
  "snippet_type": "command_line",
  "title": "",
  "code_preview": "UnrealEditor.exe &quot;C:\\Users\\user.name\\Documents\\Unreal Projects\\MyProject\\MyProject.uproject&quot; &quot;/Game/ThirdPersonBP/Maps/OpenWorldTest&quot; -run=WorldPartitionBuilderCommandlet -Builder=WorldPartitionSmartObjectCollectionBuilder",
  "lines_of_code": 1,
  "id": 234687,
  "url_signature": "eyJzbmlwcGV0X2lkIjoyMzQ2ODcsInVybF9leHBpcmVzX2F0IjoiMjAyNi0xMi0wNlQwMjozMDozMCswMDowMCJ9--69c25b1e30b0b6ead5d5f7d0dcf1b6e495e598a671a1af01c697e939c4963c42",
  "settings": {
    "is_hidden": false
  }
}
```

## World Partition PCG Builder

The **World Partition PCG Builder** loads the level completely, waits for asynchronous processes such as static mesh builds to complete, and then schedules generation on matching PCG components. When all generations are complete, it saves the World Partition level and exits.

You can start the same generation from the editor console with `pcg.BuildComponents -IncludeGraphNames=PCG_GraphA;PCG_GraphB`.

```json
{
  "type": "code_snippet",
  "description": "",
  "snippet_type": "command_line",
  "title": "",
  "code_preview": "UnrealEditor.exe &quot;C:\\Users\\user.name\\Documents\\Unreal Projects\\MyProject\\MyProject.uproject&quot; &quot;/Game/ThirdPersonBP/Maps/OpenWorldTest&quot; -Unattended -AllowCommandletRendering -run=WorldPartitionBuilderCommandlet -Builder=PCGWorldPartitionBuilder -IncludeGraphNames=PCG_GraphA;PCG_GraphB",
  "lines_of_code": 1,
  "id": 234688,
  "url_signature": "eyJzbmlwcGV0X2lkIjoyMzQ2ODgsInVybF9leHBpcmVzX2F0IjoiMjAyNi0xMi0wNlQwMjozMDozMCswMDowMCJ9--997618d4f8ed385f43d2bd35359cd5be35fdd475fe148549e3ff51a3adbc2bfd",
  "settings": {
    "is_hidden": false
  }
}
```

This builder takes the following arguments:

| Optional Argument | Description |
| --- | --- |
| `-IncludeGraphNames` | Includes a list of graph names in the generation, separated by semi-colons. If provided, the system schedules generation of all PCG components with the first graph assigned, then the same for the second graph, and so on. If omitted, PCG components are not filtered by graph. |
| `-GenerateComponentEditingModeLoadAsPreview` | Generates components that are saved with the Editing Mode **Load As Preview**. |
| `-GenerateComponentEditingModeNormal` | Generates components with Editing Mode set to **Normal**. By default, the builder generates only components that are saved with the Editing Mode **Load As Preview**. |
| `-GenerateComponentEditingModePreview` | Generates components with Editing Mode set to **Preview**. By default, the builder generates only components that are saved with the Editing Mode **Load As Preview**. |
| `-IgnoreGenerationErrors` | Submits the result to revision control regardless of errors. The errors are still reported and the job status is still Failed. By default, any error that occurs while a component is generating fails the build job and the builder does not submit the results. |
| `-IncludeActorIDs` | Includes a list of unique actor IDs separated by semi-colons. If provided, the builder generates only PCG components on matching actors. Use this argument to debug a single component or actor. |
| `-OneComponentAtATime` | Schedules generation of one component at a time and waits for each generation to finish before scheduling the next. Use this argument while debugging to ensure asynchronous processes do not interfere with each other. |
| `-PCGBuilderSettings` | Specifies a **PCGBuilderSettings** asset to use when setting up the builder. All command-line arguments override the values set in the asset. |
| `-IterativeCellLoading` | Processes the world one cell at a time instead of loading everything at once. Loaded components generate and save, then the builder unloads them before moving to the next cell. Use this argument for large worlds where loading the whole world causes memory issues. |
| `-IterativeCellSize` | Overrides the default cell size when using `-IterativeCellLoading`. The default is 25,600 cm. |
| `-AutoSubmit` | Attempts to submit the result to revision control, if available. |
| `-AssetGatherAll` | Builds the full asset registry for all assets in the project. Required if the builder needs to access assets not referenced in the level. |

## World Partition Mesh Partition Builder

The **World Partition Mesh Partition Builder** builds the compiled Mesh Partition data of a level. This builder requires rendering. The `-ReuseMode` argument controls how much of the previous build the builder reuses.

```json
{
  "type": "code_snippet",
  "description": "",
  "snippet_type": "command_line",
  "title": "",
  "code_preview": "UnrealEditor.exe &quot;C:\\Users\\user.name\\Documents\\Unreal Projects\\MyProject\\MyProject.uproject&quot; &quot;/Game/ThirdPersonBP/Maps/OpenWorldTest&quot; -run=WorldPartitionBuilderCommandlet -AllowCommandletRendering -Builder=WorldPartitionMeshPartitionBuilder -ReuseMode=ByPackageHash -SCCProvider=None",
  "lines_of_code": 1,
  "id": 234689,
  "url_signature": "eyJzbmlwcGV0X2lkIjoyMzQ2ODksInVybF9leHBpcmVzX2F0IjoiMjAyNi0xMi0wNlQwMjozMDozMCswMDowMCJ9--65cc2eddd7d9a5040e413947b66e9dfead98b2334248c5ae9021bdacb7b89aa4",
  "settings": {
    "is_hidden": false
  }
}
```

This builder takes the following arguments:

| Optional Argument | Description |
| --- | --- |
| `-ReuseMode` | Sets how the builder reuses existing compiled sections. Use one of the following values: - `ForceRebuild`: Rebuilds all compiled sections. This is the slowest mode. - `ByModifierHash`: Skips sections whose modifier hash has not changed. Requires loading the modifiers. - `ByPackageHash`: Skips sections whose dependent asset packages have not changed, and does not load the modifiers. This is the fastest mode and the default. - `ValidateHashes`: Runs both hash checks and validates them. Use this mode for debugging. |

## World Partition Virtual Heightfield Mesh Builder

The **World Partition Virtual Heightfield Mesh Builder** builds the Virtual Heightfield Mesh data in a level. It loads the entire world and requires rendering.

```json
{
  "type": "code_snippet",
  "description": "",
  "snippet_type": "command_line",
  "title": "",
  "code_preview": "UnrealEditor.exe &quot;C:\\Users\\user.name\\Documents\\Unreal Projects\\MyProject\\MyProject.uproject&quot; &quot;/Game/ThirdPersonBP/Maps/OpenWorldTest&quot; -run=WorldPartitionBuilderCommandlet -AllowCommandletRendering -Builder=WorldPartitionVirtualHeightfieldMeshBuilder",
  "lines_of_code": 1,
  "id": 234690,
  "url_signature": "eyJzbmlwcGV0X2lkIjoyMzQ2OTAsInVybF9leHBpcmVzX2F0IjoiMjAyNi0xMi0wNlQwMjozMDozMCswMDowMCJ9--84205fda6717ac0a51116542434d1de6920247db68e85bf7e1fb1141b6032cc1",
  "settings": {
    "is_hidden": false
  }
}
```

## Game Feature Action Convert Content Bundle World Partition Builder

The **Game Feature Action Convert Content Bundle World Partition Builder** converts the Content Bundles in a level into External Data Layers. The level must contain Content Bundles and have an External Data Layer manager.

```json
{
  "type": "code_snippet",
  "description": "",
  "snippet_type": "command_line",
  "title": "",
  "code_preview": "UnrealEditor.exe &quot;C:\\Users\\user.name\\Documents\\Unreal Projects\\MyProject\\MyProject.uproject&quot; &quot;/Game/ThirdPersonBP/Maps/OpenWorldTest&quot; -run=WorldPartitionBuilderCommandlet -Builder=GameFeatureActionConvertContentBundleWorldPartitionBuilder -DestinationFolder=/Game/ExternalDataLayers",
  "lines_of_code": 1,
  "id": 234691,
  "url_signature": "eyJzbmlwcGV0X2lkIjoyMzQ2OTEsInVybF9leHBpcmVzX2F0IjoiMjAyNi0xMi0wNlQwMjozMDozMCswMDowMCJ9--89043b1bc02a45792dc64bd0ba47900f5da957b90d49a1264b7bb81a940fefd1",
  "settings": {
    "is_hidden": false
  }
}
```

This builder takes the following arguments:

| Optional Argument | Description |
| --- | --- |
| `-DestinationFolder` | Sets the content folder where the builder creates the External Data Layer assets. |
| `-ContentBundles` | Sets a list of the Content Bundles to convert. If omitted, the builder converts every Content Bundle in the level. |
