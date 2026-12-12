# Using PCG with World Partition

> Source: https://dev.epicgames.com/documentation/en-us/unreal-engine/using-pcg-with-world-partition-in-unreal-engine

> Application Version: 5.8

When PCG assets are assigned to a [World Partition - Data Layer](https://dev.epicgames.com/documentation/unreal-engine/world-partition-data-layers-in-unreal-engine?application_version=5.8) and a [HLOD Layer](https://dev.epicgames.com/documentation/unreal-engine/world-partition-hierarchical-level-of-detail-in-unreal-engine?application_version=5.8), the PCG graph generates the actors and assigns them to the same data layer and HLOD layer.

## Using Data Layers

In the example below, there are two [partitioned](https://dev.epicgames.com/documentation/unreal-engine/using-pcg-generation-modes-in-unreal-engine?application_version=5.5) PCG volumes. One generates rock meshes and is assigned to the **DL\_Rocks** data layer. The other generates tree meshes and is assigned to the **DL\_Trees** data layer.

![A generated tree selected in the Data Layers window. It is assigned to the DL_Trees data layer.](https://dev.epicgames.com/community/api/documentation/image/e52f8744-5946-433e-bdd6-0c92abcbeff0)

Selecting the generated meshes in the **Data Layers** window shows that the rocks are automatically assigned to **DL\_Rocks** and the trees are automatically assigned to **DL\_Trees**.

### Data Layer Settings for Spawn Actor and Create Target Actor Nodes

The Spawn Actor and Create Target Actor nodes each have a setting called Data Layer Source Type that controls how the node assigns actors to a Data Layer.

![The Data Layer Settings.](https://dev.epicgames.com/community/api/documentation/image/3dd32140-8f62-41b9-8ec3-2f616251e459)

The Data Layer Source Type can be set to the following options:

- **Self**: The Spawn Actor or Create Target Actor node assigns the same Data Layers to the spawned actors as the source PCG Component actor.
- **Data Layer References**: The node assigns Data Layers using an input Param Data set by the **Data Layer Reference** **Attribute**.

The Spawn Actor and Create Target Actor nodes support filtering using the **Included Data Layers** and **Excluded Data Layers** properties, which can be inputs or direct references.

There is also an **Add Data Layers** category where you can specify additional Data Layers to assign, either as input or as direct references.

### Get Actor Data Layers

The **Get Actor Data Layers** node reads the **ActorReference** attribute from the inputs, and then outputs all the Data Layers used by those inputs into the **DataLayerReference** attribute. The output is a single Param Data that contains one entry per Data Layer asset.

![The Get Actor Data Layers node](https://dev.epicgames.com/community/api/documentation/image/937fbfdc-d417-4d80-b813-e10c6e265a3f)

### Partition by Actor Data Layers

The **Partition by Actor Data Layers** node takes Point Data as input, and outputs one or more partitions of Point Data based on the Data Layers in the input Point Data.

![The Partition by Actor Data Layers node.](https://dev.epicgames.com/community/api/documentation/image/6c46badf-524e-4076-8151-24d110bc36b8)

The node resolves input points using an **ActorReference** attribute to get the Data Layers used by the Actor. Then it creates a Point Data and a Data Layer Partition for every combination of those Data Layers found on the input.

To include or exclude data layers from the process, use the **Included Data Layers** and **Excluded Data Layers** inputs on the node, or use **DataLayer** asset references in the node settings.

![Using a DataLayer asset reference in the node settings](https://dev.epicgames.com/community/api/documentation/image/6a9c7704-7b69-4448-b639-65e7e228d0a9)

_Using a DataLayer asset reference in the node settings_

When using Included Data Layers, any other Data Layer will be ignored. When using Excluded Data Layers, all Data Layers will be considered except for the excluded Data Layers.

#### Example 1

The input data has three Points that point to three different actors. One actor uses **DataLayerA**, and the other two actors use **DataLayerB**.

The output will include two Point Data, and two Data Layer Partitions (stored as Param Data).

The first Point Data will contain the point that is using **DataLayerA.**The second Point Data will contain both points that are using **DataLayerB**.

The first Data Layer Partition will contain one entry with a **DataLayerReference** attribute pointing to the **DataLayerA** asset. The second partition will contain one entry with a **DataLayerReference** attribute pointing to the **DataLayerB** asset.

#### Example 2

The input has the following Points:

- a Point that resolves to **DataLayerA**
- a Point that resolves to **DataLayerB**
- a Point that resolves to both **DataLayerA** and **DataLayerB**

The output will include three Point Data with a single point each, and three Param Data.

The first Point Data will contain the point that is using DataLayerA. The second Point Data will contain the point that is using DataLayerB. The third Point Data will contain the point that is using both **DataLayerA** and **DataLayerB**.

The first Data Layer Partition will contain one entry with a DataLayerReference attribute pointing to the DataLayerA asset. The second partition will contain one entry with a DataLayerReference attribute pointing to the DataLayerB asset.  The third partition will contain two entries, one that points to the **DataLayerA** asset and one that points to the **DataLayerB** asset.

### Data Layers in the PCG Builder Asset

When using World Partition to create your level, you can create a **PCG Builder** **Settings** asset. The PCG Builder Settings asset has multiple array settings you can use to define which PCG graphs to use and which data layers to include. By default both **Load Editor Only Data Layers** and **Load Activated Runtime Data Layers** are enabled; you can disable them to limit which data layers are available to the PCG builder.

![Data Layers in the PCG builder settings asset.](https://dev.epicgames.com/community/api/documentation/image/eb0fa2bd-e9d8-4886-99cd-7d8447e0194d)

_Data Layers in the PCG builder settings asset._

## Using HLOD Layers

In the example below, there is a **Surface Sampler** that generates rock meshes.

![A Blueprint graph showing a Surface Sampler.](https://dev.epicgames.com/community/api/documentation/image/f1322cb6-2d1d-438f-944f-c846ab91d05a)

The PCG Graph that contains the sampler is set to assign all of its components and actors to an HLOD layer called **MyHLODLayer**that belongs to the graph's associated **PCG Volume** actor.

![The PCG graph's HLOD settings.](https://dev.epicgames.com/community/api/documentation/image/28b5f901-c811-4bb2-b307-e1ceae165906)

Selecting the generated meshes shows that the generated rocks are automatically assigned to **MyHLODLayer**.

![Multiple rock meshes are selected. All of them are assigned to MyHLODLayer.](https://dev.epicgames.com/community/api/documentation/image/ae0eb816-f39f-40c7-a367-4eed01b44a48)

### HLOD Settings for Spawn Actor and Create Target Actor Nodes

The Spawn Actor and Create Target Actor nodes each have a setting called **HLODSource Type** that controls how the node assigns actors to an HLOD Layer.

![The HLODSource Type setting](https://dev.epicgames.com/community/api/documentation/image/a9868279-26e0-4eca-9424-b71c5b157a10)

The **HLODSource Type** can be set to the following options:

- **Self**: The Spawn Actor or Create Target Actor node assigns the same HLOD Layer to the spawned actors as the source PCG Component actor.
- **Reference**: The node assigns an HLOD Layer through a direct reference to the HLOD Layer on the node settings.
- **Template**: The node uses the HLOD Layer reference from its Template Actor.
