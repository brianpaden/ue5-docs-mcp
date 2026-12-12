# Using PCG with GPU Processing

> Source: https://dev.epicgames.com/documentation/en-us/unreal-engine/using-pcg-with-gpu-processing-in-unreal-engine

> Application Version: 5.8

The **Procedural Content Generation Framework (PCG)** is a toolset for creating your own procedural content and tools inside Unreal Engine. **PCG GPU Processing** provides technical artists and designers with the ability to send many PCG processing tasks directly to the GPU to free up resources on the CPU.

PCG GPU processing is efficient for a variety of tasks, such as point processing, [Runtime Generation](https://dev.epicgames.com/documentation/unreal-engine/using-pcg-generation-modes-in-unreal-engine?application_version=5.8#using-runtime-generation), and [static mesh spawning](https://dev.epicgames.com/documentation/unreal-engine/procedural-content-generation-framework-node-reference-in-unreal-engine?application_version=5.5#spawner).

```json
{
  "type": "callout",
  "callout_type": "note",
  "blocks": [
    {
      "type": "paragraph",
      "content": "\nGPU processing is currently available on a <a data-anchor-id=\"16988\" data-document-id=\"4500885\" href=\"https://dev.epicgames.com/documentation/unreal-engine/using-pcg-with-gpu-processing-in-unreal-engine?application_version=5.6#supported-nodes\">small number of nodes</a>, \nincluding the Copy Points and Static Mesh Spawner, as well as a new \nCustom HLSL node has been added which can be scripted using the <a href=\"https://learn.microsoft.com/en-us/windows/win32/direct3dhlsl/dx-graphics-hlsl\">HLSL language</a>. Additional nodes that support GPU Execution will be available in the future.\n\n",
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

Nodes that are set to target the GPU are labeled with **GPU** in the PCG Graph. A subset of connected GPU nodes executes together on the GPU efficiently and is called a **Compute Graph**.

![PCG GPU Compute Graph example](https://dev.epicgames.com/community/api/documentation/image/3e355379-eb7d-4260-8629-03ceff4a13e2)

| Number | Description |
| --- | --- |
| 1 | Transferring data between the CPU and GPU. These points represent a performance cost. |
| 2 | GPU execution nodes that are executed together. |

Targeting the GPU may give performance increases over CPU execution when there are enough points in the data to fully utilize the GPU hardware. Additionally, a sequence of connected GPU nodes with a GPU-enabled Static Mesh Spawner node provides a fast path for [static mesh spawning](https://dev.epicgames.com/documentation/unreal-engine/procedural-content-generation-framework-node-reference-in-unreal-engine?application_version=5.5#spawner).

It is important to note that there is a CPU cost for transferring data between the CPU and GPU, and for preparing a compute graph for execution. Therefore the optimal way to use the GPU execution feature is to group GPU-enabled nodes together, and minimize how much data is transferred into and out of each compute graph.

## Authoring High Performance Graphs

The following guidelines are recommended for authoring efficient runtime PCG graphs.

- Use Hierarchical Generation to run nodes on large grids or the Unbounded grid level to factor out shared work and minimize the amount of work done on smaller grids.
- Prefer GPU nodes which are dispatched as compute shaders and execute efficiently on GPU hardware.
- Minimize data transfers between CPU and GPU which are computationally costly. Uploads of data from CPU to GPU are indicated via small yellow up arrow badges on nodes, and downloads of data from GPU back to CPU are indicated via small yellow down arrow badges.

## Supported Nodes

### Custom HLSL Node

The Custom HLSL node can be used for arbitrary data processing tasks to be scripted via user created HLSL source code. The source code is injected into a compute shader and executed over data elements in parallel on GPU hardware.

```json
{
  "type": "callout",
  "callout_type": "note",
  "blocks": [
    {
      "type": "paragraph",
      "content": "This node provides low level access to GPU hardware and is available for advanced users.",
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

| **Option** | **Description** |
| --- | --- |
| **Kernel Type** | Selects a preset for the behavior of the node. The available options are documented in the [Custom HLSL Node Kernel Types](https://dev.epicgames.com/documentation/unreal-engine/using-pcg-with-gpu-processing-in-unreal-engine?application_version=5.6#custom-hlsl-node-kernel-types) section below. |
| **Input Pins** | Defines the data that is taken as input. Opening the rollout provides the following options: **Label**: Name displayed on the input pin. **Usage**: Not relevant for the Custom HLSL node. **Allowed Types**: Defines the data type that this input will accept. **Allow Multiple Data**: Provides for multiple data on the same pin, if checked. Used with only certain data types. **Allow Multiple Connections**: Currently disabled for all GPU node input pins. **Pin Status**: Not relevant for Custom HLSL node. **Tooltip**: Defines the tooltip displayed to users. |
| **Output Pins** | Defines the data that is output from the node. Contains the same options as the Input Pins, with additional options for setting up the output data. These are covered in the section [Pin Setup](https://dev.epicgames.com/documentation/unreal-engine/using-pcg-with-gpu-processing-in-unreal-engine?application_version=5.6#pin-setup) below. |
| **Kernel Source Override** | Used to replace your **Shader Source** field with a UComputeSource asset. |
| **Additional Sources** | Allows referencing additional UComputeSource assets to be bundled with your Custom HLSL node. |
| **Mute Unwritten Pin Data Errors** | Mutes warnings on output pins with potentially uninitialized data. |
| **Seed** | Defines the seed value used to drive random generation. |
| **Dump Cooked HLSL** | Prints the cooked HLSL data into the log when it is generated for debugging. |
| **Dump Data Descriptions** | Prints the data descriptions of the input and output data into the log when it is generated for debugging. |
| **Print Shader Debug Values** | Provides simple debug logging from shader code. Covered in the [Debugging Custom HLSL](https://dev.epicgames.com/documentation/unreal-engine/using-pcg-with-gpu-processing-in-unreal-engine?application_version=5.6#debugging-custom-hlsl) section below. |
| **Trigger Render Captu****r****e** | If a GPU debugger is attached and the graph is currently being debugged, then the next execution of the graph will trigger a scoped render capture of the dispatch of the kernels associated with this node. |

### HLSL Source Editor

The HLSL Source Editor provides quick authoring of Custom HLSL nodes. It can be found in the PCG Graph editor under **Window > HLSL Source Editor**, or by selecting a Custom HLSL node and clicking the **Open Source Editor** button in the node settings.

The HLSL Source Editor has three parts:

- **Declarations panel**
- **Shader Functions**
- **Shader Source**

![PCG HLSL Source Editor](https://dev.epicgames.com/community/api/documentation/image/d6e6f8c5-8ddf-476d-ae7f-7ca5283c367f)

The **Declarations panel** serves as an API reference for writing your shader code. The declarations are automatically generated from the Custom HLSL node settings, such as the kernel type and input/output pin settings.

The **Shader Functions** field allows authors to create reusable functions to call in their **Shader Source**.

The **Shader Source** field is where you implement the main entry point for your kernel implementation.

### Custom HLSL Node Kernel Types

The **Kernel Type** defines a preset for the behavior of the node.

#### Point Processor

The **Point Processor** kernel type is ideal for modifying points. It requires the primary input and output pin to be of type Point, and executes the HLSL code once for each point. Data sent by the primary output pin has the same layout as the primary input pin, meaning the number of data and number of elements are identical.

All points in the primary output are automatically initialized from the primary input, so it is only necessary to set output attributes that should be changed.

You can also use the Point Processor to create additional input and output pins which you must configure manually to set the desired data type and data/element counts.

![Custom HLSL node Point Processor](https://dev.epicgames.com/community/api/documentation/image/7b719bbd-9bae-4f1d-b596-ae1d049c6139)

#### Point Generator

The **Point Generator** kernel type is ideal for creating and populating a set of points. It requires the primary output pin to be of type Point, and executes the HLSL code once for each point.

This kernel type has the following additional options:

| **Option** | **Description** |
| --- | --- |
| **Num Elements** | Determines the number of points that are generated. The shader code is executed on each generated point. |

![Custom HLSL node Point Generator](https://dev.epicgames.com/community/api/documentation/image/05cf3cde-4856-4cc9-8849-87a29381f010)

Similar to the Point Processor, you can use the Point Generator to create additional input and output pins which you must configure manually to set the desired data type and data or element counts.

#### Attribute Processor

The **Attribute Processor** kernel behaves similarly to the Point Processor kernel, forwarding attribute sets from the primary input pin to the primary output pin. The kernel will execute one thread per element in the input attribute set(s).

#### Custom

The **Custom** kernel type exposes fine-grained control over the execution for advanced use cases. Unlike the other two kernel types, there are no settings enforced on the input or output pins, as the node does not assume any specific relationship between the input and output. The output data must be configured in the output pin settings which are documented below. The number of threads that should execute the shader code must also be configured.

![Custom HLSL node Custom](https://dev.epicgames.com/community/api/documentation/image/6e39fe59-7b57-4d79-a375-ea1ea52d8d27)

This kernel type has the following additional options:

| **Option** | **Description** |
| --- | --- |
| **Dispatch Thread Count** | Determines the number of threads the shader code uses to execute. The following modes are available: **From First Output Pin**: Dispatches one thread per data element (e.g. per point) on the first output pin. Can have a user-defined thread multiplier. **Fixed Thread Count**: Defines a specific thread count. **From Product of Input Pins**: Dispatches a thread per data element coming from one or more input pins. Can have a user-defined thread multiplier. |

### Pin Setup

Any pins not driven by the  **Kernel Type** should be configured manually.

For output pins, it is required to explicitly describe the data size and layout, which can be set under the **GPU Properties** dropdown in the output pin settings.

| **Option** | **Description** |
| --- | --- |
| **Initialization Mode** | Describes how the output data for this pin will be initialized. The menu contains the following modes: **From First Output Pin**: Dispatches one thread per element on the first output pin. Can have a user-defined thread multiplier. **Fixed Thread Count**: Defines a specific thread count. **From Product of Input Pins**: Dispatches a thread per data element coming from one or more input pins. Can have a user-defined thread multiplier. |
| **Pins to Initialize From** | Defines the input pins to initialize this pin's data from. |
| **Data Count Mode** | Defines the number of data objects. The menu contains the following modes: **From Input Data**: Acquire data counts from the **Pins to Initialize From**. **Fixed**: Specifies a number of data to output. |
| **Data Multiplicity** | Combines data counts if there are multiple **Pins to Initialize From**. Available modes: **Pairwise**: A data item is produced for each pair/tuple/etc. of input data items across the input pins. Requires all pins to have the same number of data. **Cartesian**: If there are two input pins with N and M data items respectively, the output will have NxM data items. |
| **Element Count Mode** | Defines the number of elements. The menu contains the following modes: **From Input Data**: Acquire element counts from the **Pins to Initialize From**. **Fixed**: Specify a number of elements to output. |
| **Element Multiplicity** | Combines element counts if there are multiple **Pins to Initialize From**. Available modes: **Product**: Element count will be the product of the elements in each pair/tuple/etc. of input data. **Sum**: Element count will be the sum of the elements in each pair/tuple/etc. of input data. |
| **Attribute Inheritance Mode** | Defines how to inherit attribute names, types, and values. The menu contains the following modes: **None:** No attributes inherited from **Pins to Initialize From**. **Copy Attribute Setup**: Takes attribute names and types from **Pins to Initialize From**. Pins declared first will take priority during conflicts. Does not copy values. |
| **Attributes to Create** | Defines a list of new attributes to create on the output data. |

### Debugging Custom HLSL

The **Debug Display** (default hotkey ‘D’) and **Inspection** (default hotkey ‘A’) features work for GPU nodes and enable inspection of the data flowing through the GPU nodes.

It is also possible to debug custom shader code by toggling the **Print Shader Debug Values** option on the Custom HLSL node. This exposes a new function `WriteDebugValue`, which can be used to write float values to a buffer which gets logged during execution. The buffer size is controlled by the **Debug Buffer Size** property.

### Examples

#### Example 1: Height Offset Using a Sine Wave

In the example below, a **Point Processor** is used to apply a sine wave-based height offset to a set of points.

The following code is added to the **Shader Source** field of HLSL Source Editor window:

```json
{
  "type": "code_snippet",
  "description": "",
  "snippet_type": "hlsl",
  "title": "",
  "code_preview": "// Get the position of the incoming point from input pin ‘In’.\nfloat3 Position = In_GetPosition(In_DataIndex, ElementIndex);\n\n// Compute a sine wave with amplitude 500cm and wavelength 400cm.\nconst float Wave = 500.0f * sin(Position.x / 400.0f);\n\n// Add the wave to the Z coordinate of the point’s position.\nPosition.z += Wave;\n\n// Write the offset position to the output point on pin ‘Out’.\n",
  "lines_of_code": 11,
  "id": 232764,
  "url_signature": "eyJzbmlwcGV0X2lkIjoyMzI3NjQsInVybF9leHBpcmVzX2F0IjoiMjAyNi0xMi0wNlQwMjozMDoxOSswMDowMCJ9--17b0ac8d6bdd91a5595cc249a1b0641d162b4fc3ed76fcd1682fdc10d61c25fb",
  "settings": {
    "is_hidden": false
  }
}
```

![Height offset using a sine wave](https://dev.epicgames.com/community/api/documentation/image/880f2069-4062-491c-9ed9-320c47085aff)

![Source editor code for height offset using a sine wave](https://dev.epicgames.com/community/api/documentation/image/9139c047-83e0-475a-b62a-01595dea132c)

#### Example 2: Creating an Attribute

In the example below, a Point Generator is used to create a grid of points, and uses an attribute set to control the height of the grid.

The following code is added to the **Shader Source** field of **HLSL Source Editor** window:

```json
{
  "type": "code_snippet",
  "description": "",
  "snippet_type": "hlsl",
  "title": "",
  "code_preview": "// Get PCG Component bounds.\nconst float3 BoundsMin = GetComponentBoundsMin();\nconst float3 BoundsMax = GetComponentBoundsMax();\n\n// Get the current point position in a 2D grid, based on the \n// number of points and the component bounds.\nfloat3 Position = CreateGrid2D(ElementIndex, NumPoints, BoundsMin, BoundsMax);\nPosition.z += InHeight_GetFloat(0, 0, &#39;GridHeight&#39;);\n\n// Set the point&#39;s position.\n",
  "lines_of_code": 11,
  "id": 232765,
  "url_signature": "eyJzbmlwcGV0X2lkIjoyMzI3NjUsInVybF9leHBpcmVzX2F0IjoiMjAyNi0xMi0wNlQwMjozMDoxOSswMDowMCJ9--d89d077b3286a73e94db70f834537d510864e465a3537bbca7f7b2276a2e719a",
  "settings": {
    "is_hidden": false
  }
}
```

Attributes can be accessed in shader code using the provided Get and Set functions, and querying the attribute by name by wrapping it in apostrophes. For example, ‘GridHeight’.

![Creating an attribute](https://dev.epicgames.com/community/api/documentation/image/594c7f20-afc3-464c-aa37-f3b756f4c151)

![Creating an attribute source editor code](https://dev.epicgames.com/community/api/documentation/image/ec953337-c60d-4166-a6b6-5cf348642988)

#### Example 3: Spawning Random Meshes on a Landscape

The Custom HLSL node is also capable of running a sequence of operations.

In the example below, the shader code performs the following operations:

- Creates several points on a landscape.
- Applies a random position adjustment to each point.
- Sets the point position.
- Writes a random seed value to each point.
- Reads an attribute set containing a list of static meshes and assigns a random mesh to each point.

Downstream of the Custom HLSL node is a **Static Mesh Spawner** with GPU execution enabled and the mesh attribute set to `MeshPath`.

```json
{
  "type": "callout",
  "callout_type": "note",
  "blocks": [
    {
      "type": "paragraph",
      "content": "On the GPU attributes of type String, Name, Soft Object Path, Soft Class Path become <code class=\"inline-code\">StringKeys</code>, which uniquely identify each string.",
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

The following code is added to the **Shader Source** field of **HLSL Source** window:

```json
{
  "type": "code_snippet",
  "description": "",
  "snippet_type": "hlsl",
  "title": "",
  "code_preview": "// Get generation volume bounds\nconst float3 BoundsMin = GetComponentBoundsMin();\nconst float3 BoundsMax = GetComponentBoundsMax();\n\n// Compute a position on a 2D grid within the volume.\nfloat3 Pos = CreateGrid2D(ElementIndex, NumPoints, BoundsMin, BoundsMax);\n\n// Initialize the random seed from the position.\nuint Seed = ComputeSeedFromPosition(Pos);\n\n",
  "lines_of_code": 30,
  "id": 232766,
  "url_signature": "eyJzbmlwcGV0X2lkIjoyMzI3NjYsInVybF9leHBpcmVzX2F0IjoiMjAyNi0xMi0wNlQwMjozMDoxOSswMDowMCJ9--84706984d8c4bf278b20a4cd72656450a29119230032999d6a3279096374c4d7",
  "settings": {
    "is_hidden": false
  }
}
```

![Spawning random meshes on a landscape](https://dev.epicgames.com/community/api/documentation/image/ef301b62-243c-4932-b72c-afade27434e6)

![Spawning random meshes on a landscape source editor code](https://dev.epicgames.com/community/api/documentation/image/14f3184b-8965-4a47-88bc-a95e1ba69694)

### Static Mesh Spawner Node

You can cause the Static Mesh Spawner node to execute on the GPU by toggling the **Execute on GPU** option in the node settings.

#### Procedural Instancing

When the Static Mesh Spawner is set to run on the GPU, it sets up mesh instances entirely on the GPU, saving CPU time and memory. This uses the **Procedurally Instanced Static Mesh Component**. This can be a very efficient path for spawning meshes, but is experimental and comes with the following tradeoffs:

- Instances are not persisted or saved in any way. They exist only at runtime in GPU memory. Therefore the primary use case is **Runtime Generation**. Static Baked Lighting and HLOD require persisted instance information and are also not supported at this time.
- Several features currently require CPU access to instance data and are not supported: Collisions / physics Navigation Ray tracing Affecting Distance Field lighting

The GPU implementation is Experimental and not all Static Mesh Spawner features are supported.

### Mesh Selector Types

The following mesh selectors are supported when executing on the GPU, and due to how instances are allocated, there are slight differences in behavior.

- Weighted (**PCGMeshSelectorWeighted**) Similar to the CPU implementation, this mode uses the input point random seeds and the configured selection weights to randomly select the mesh for each instance. These meshes must be set on the node rather than driven by attribute. The system uses weights to determine how many instances should be allocated for each mesh. An over allocation is made based on a heuristic to minimize the chance of saturating the allocation for one or more primitives and losing instances. This mode relies on the **Seed** attribute on points being well-initialized, for example using the provided shader function `ComputeSeedFromPosition()`. If all point seeds are set to the same value, the same selection will be made for all points and the estimated allocation may be exceeded which will result in instances missing from the result.
- By-Attribute (**PCGMeshSelectorByAttribute**)
- Other mesh selector types (for example, **PCGMeshSelectorWeightedByCategory**) are not currently supported when executing on GPU.

The final allocated instance counts can be inspected by selecting the generated **procedurally instanced static mesh components** and checking the **Num Instances** property.

### Instance Data Packing

Similar to CPU execution, attributes can be packed into instance data.

The system needs to know prior to GPU execution how many attributes will be packed, and therefore only the by-attribute packer type (**PCGInstanceDataPackerByAttribute**) is supported.

### Component-less Spawning Via FastGeo

```json
{
  "type": "callout",
  "callout_type": "warning",
  "blocks": [
    {
      "type": "paragraph",
      "content": "The FastGeo spawning path is Experimental.",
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

Rather than using actor components to spawn primitives, we have Experimental support for spawning primitives via FastGeo components. These are simpler and more compact than actor components, and require significantly less Game Thread time for setup and tear down.

To enable this path, enable the experimental PCGFastGeoInterop plugin, and enable the CVar `pcg.RuntimeGeneration.ISM.ComponentlessPrimitives`. The results should be visually identical, but spawned using a more efficient path.

### Other Nodes

The following nodes currently support GPU execution:

- Attribute Partition
- Copy Points
- Cull Points Outside Actor Bounds
- Custom HLSL
- Data Count
- Normal to Density
- Static Mesh Spawner
- Transform Points

## Compute Sources

**Compute Source** assets make sharing source code easier and reduces code duplication between nodes.

The assets support in-line editing of HLSL source code with syntax highlighting, and PCG specific syntax like data labels and attribute names.

Compute Source assets can also reference other Compute Source assets by using the **Additional Sources** property which creates dependency hierarchies between multiple compute sources.

![Compute source assets](https://dev.epicgames.com/community/api/documentation/image/ebf215e9-d878-4e69-9d7c-0ee10d99196b)

## Data Labels

Data labels can be used to reference data by label rather than index in Custom HLSL source. Data labels are communicated on data through tags with the prefix PCG\_DATA\_LABEL.

Some nodes automatically label their output data, including:

- **Get Texture Data**
- **Get Virtual Texture Data**
- **Generate Grass Maps**

![Data labels 1](https://dev.epicgames.com/community/api/documentation/image/ba402b9a-fb33-4612-92fb-82f3da617d28)

![Data labels 2](https://dev.epicgames.com/community/api/documentation/image/38fa8848-f41e-4aa6-8d82-68839e2e5709)

## Sampling Landscape Heights

A common use case is scattering assets on a landscape, and a few paths exist for sampling landscape height information with different trade-offs:

- Default: Upload heights to GPU from Landscape Collision Components Used when Get Landscape Data with default settings is connected directly to a Landscape input pin on a GPU node. Robust, does not depend on virtual textures. Uses some game thread time to gather and upload the height data.
- Landscape Height Runtime Virtual Texture See Using Virtual Textures in PCG section below for details about setting up this path. Efficient, kernels can access height data directly on the GPU without CPU involvement. Relies on the Virtual Texture being sufficiently populated which can be problematic to ensure in all cases.
- Generate Landscape Textures node Generates landscape height maps (and optionally grass maps) directly on the GPU using data from the landscape system. Efficient, does not require CPU involvement. Robust, does not depend on Runtime Virtual Textures

## Generating Grass Maps

PCG supports sampling **Landscape Grass Layers** from a specified Landscape material to support runtime procedural generation workflows.

1. Set up your Landscape material with a **Landscape Grass Output** node. For more information on setting up a Landscape material, see [Landscape Materials](https://dev.epicgames.com/documentation/unreal-engine/landscape-materials-in-unreal-engine?application_version=5.8). ![Landscape material with a landscape grass output node](https://dev.epicgames.com/community/api/documentation/image/64539e5b-695a-4406-a07b-3232a99ee833)
2. Connect your landscape data into a **Generate Grass Maps** node. Select your desired grass types directly using override or through exclusion.
3. Sample your grass map textures. You can sample by index or by the automatically assigned data labels. The following code is added to the **Shader Source** field of **HLSL Source Editor** window:

```json
{
  "type": "code_snippet",
  "description": "",
  "snippet_type": "cpp_programming",
  "title": "",
  "code_preview": "float3 Min = GetComponentBoundsMin();\nfloat3 Max = GetComponentBoundsMax();\n\nfloat3 Position = CreateGrid2D(ElementIndex, NumPoints, Min, Max);\nuint Seed = ComputeSeedFromPosition(Position);\nPosition.xy += (float2(FRand(Seed), FRand(Seed)) - 0.5) * 45.0;\nPosition.z = LS_GetHeight(Position);\n\nfloat Density = FRand(Seed);\nfloat Thresh = GrassMaps_SampleWorldPos(&#39;GSM_PCGGrass1&#39;, Position.xy).x;\n",
  "lines_of_code": 21,
  "id": 232767,
  "url_signature": "eyJzbmlwcGV0X2lkIjoyMzI3NjcsInVybF9leHBpcmVzX2F0IjoiMjAyNi0xMi0wNlQwMjozMDoxOSswMDowMCJ9--9c37d9b2b394bb43f0f58cf17afa2b89b3e7be23fd9cc43d8fb3897ed55c20ca",
  "settings": {
    "is_hidden": false
  }
}
```

![Generate grass maps node](https://dev.epicgames.com/community/api/documentation/image/ec46d711-a4fa-4516-838b-7c7561bc33de)

```json
{
  "type": "callout",
  "callout_type": "tip",
  "blocks": [
    {
      "type": "paragraph",
      "content": "If you plan to sample your grass map textures only on the GPU, you can toggle <b>Skip Readback to CPU</b> in the PCG Graph for significant performance improvements.",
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

![Generate grass maps - skip Readback to CPU](https://dev.epicgames.com/community/api/documentation/image/ee9f0ca0-e834-49a0-a284-6b7a57ef3782)

Painted landscape layers:

![Painted landscape layers](https://dev.epicgames.com/community/api/documentation/image/5adbe036-ef20-4ff4-bb02-7d1301ddf594)

Resulting generation:

![Grass map generation](https://dev.epicgames.com/community/api/documentation/image/785cee84-4c9d-4531-baae-927bbfe9898b)

## Using Virtual Textures in PCG

PCG supports using virtual textures as part of your procedural content generation workflow.

### Virtual texture sampling

Virtual textures can be sampled from Landscape data to improve the performance of height sampling.

#### Example 1: Landscape Height Virtual Texture

To sample Landscape data using virtual textures, make sure **Sample Virtual Textures** is toggled on in the **Get Landscape Data** node settings. This gives the ability to the **Landscape Data** node to use any virtual textures provided through the corresponding **Landscape Material**.

```json
{
  "type": "callout",
  "callout_type": "note",
  "blocks": [
    {
      "type": "paragraph",
      "content": "This only affects GPU sampling.",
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

```json
{
  "type": "code_snippet",
  "description": "",
  "snippet_type": "hlsl",
  "title": "",
  "code_preview": "// Get Position and Height\nfloat3 Position = CreateGrid2D(ElementIndex, NumPoints, GetComponentBoundsMin(), GetComponentBoundsMax());\nPosition.z = A_GetHeight(Position);\n\n// Get Normal and Orientation\nconst float3 Normal = A_GetNormal(Position);\nconst FQuat Orientation = QuatFromNormal(Normal);\n\n// Get Base Color\nconst float3 BaseColor = A_GetBaseColor(Position);\n",
  "lines_of_code": 15,
  "id": 232768,
  "url_signature": "eyJzbmlwcGV0X2lkIjoyMzI3NjgsInVybF9leHBpcmVzX2F0IjoiMjAyNi0xMi0wNlQwMjozMDoxOSswMDowMCJ9--98c34352690b0fd7ace85ceeb45db96148316a19109a06a05b2878d0931fab3b",
  "settings": {
    "is_hidden": false
  }
}
```

![Landscape data generated using virtual textures](https://dev.epicgames.com/community/api/documentation/image/d5ec53b0-4080-46d8-b100-9406822d928d)

#### Example 2: Virtual Texture Data

To sample a virtual texture, query the world for runtime virtual texture components. Each one will produce a virtual texture data, tagged with a data label for the runtime virtual texture asset.

```json
{
  "type": "code_snippet",
  "description": "",
  "snippet_type": "cpp_programming",
  "title": "",
  "code_preview": "float3 Position = CreateGrid2D(ElementIndex, NumPoints, GetComponentBoundsMin(), GetComponentBoundsMax());\n\n// Sample virtual textures\nbool bInsideVolume;\nfloat3 BaseColor;\nfloat Specular;\nfloat Roughness;\nfloat WorldHeight;\nfloat3 Normal;\nfloat Displacement;\n",
  "lines_of_code": 19,
  "id": 232769,
  "url_signature": "eyJzbmlwcGV0X2lkIjoyMzI3NjksInVybF9leHBpcmVzX2F0IjoiMjAyNi0xMi0wNlQwMjozMDoxOSswMDowMCJ9--66118314d42ac92dde02c2d1a062248b1158df58f778942cfa6f76c59195313f",
  "settings": {
    "is_hidden": false
  }
}
```

![Virtual texture data](https://dev.epicgames.com/community/api/documentation/image/18c3a514-8e78-4b51-9ddc-97dcf0b3d55f)

### Virtual Texture Priming

It’s important to make sure the virtual textures are primed before generation, otherwise your sampling results may be inaccurate.

To request virtual texture priming, add a graph parameter of type `FPCGVirtualTexturePrimingInfo` to your PCG Graph. This exposes the following options:

| **Virtual Texture** | Defines the virtual texture to be primed. |
| --- | --- |
| **Grid** | Defines the largest grid on which the virtual texture is sampled in the graph. The virtual textures are primed for the generation radius dictated by this grid. |
| **World Texel Size** | Defines the desired size of a texel in the primed virtual texture. This will determine what mipmap level should be primed. |

You can control virtual texture priming using the console command `pcg.VirtualTexturePriming.Enable`. You can debug this feature using the command `pcg.VirtualTexturePriming.DebugDrawTexturePrimingBounds`.

![VIrtual texture priming](https://dev.epicgames.com/community/api/documentation/image/9c95115f-f715-4d3b-99a3-3f1f5356e22d)
