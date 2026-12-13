# Mesh Terrain Material

> Source: https://dev.epicgames.com/documentation/en-us/unreal-engine/mesh-terrain-material-in-unreal-engine

> Application Version: 5.8

An overview of how to use mesh terrain material.

## Mesh Partition Nodes

Mesh partition data is available in the Material graph. The available mesh partition nodes are:

- Mesh Partition Resource
- Mesh Partition Channel Sample
- Mesh Partition Channel Sample Index
- Mesh Partition Channel Inspector
- Mesh Partition Tex Coord

### Mesh Partition Resource

This node provides the mesh partition channel texture to the material.

![MeshPartitionResource node](https://dev.epicgames.com/community/api/documentation/image/430538c5-2863-4231-bc95-8f2d42d69b16)

### Mesh Partition Channel Sample

This node samples a mesh partition channel by name. You must specify a mesh partition definition to get a list of available channels.

![Mesh Partition Channel Sample node](https://dev.epicgames.com/community/api/documentation/image/1e52c5e0-2b2f-4090-bffa-1d1cf2b4873a)

![Mesh Partition Channel Sample node settings](https://dev.epicgames.com/community/api/documentation/image/9ef8a529-dc1d-4df8-a50a-458dea10f0fd)

| **Channel** | Select a weight channel defined in the selected mesh partition definition. Select the MPD first to populate the list. |
| --- | --- |
| **Mesh Partition Definition** | Select a mesh partition definition asset from the content browser. |

### Mesh Partition Channel Sample Index

This node samples a mesh partition channel by reading it by index instead of doing so by name.

![Mesh Partition Channel Sample Index node](https://dev.epicgames.com/community/api/documentation/image/bf5b0f4c-aa54-4b4e-a46d-f6a12c5b3e9f)

### Mesh Partition Channel Inspector

This node is used for debug purposes, it displays one unique color for each mesh partition channel.

![Mesh Partition Channel Inspector node](https://dev.epicgames.com/community/api/documentation/image/cb882413-6a5b-422c-887f-7684809f16d1)

### Mesh Partition Tex Coord

This node returns the UVs of the mesh partition geometry.

![Mesh Partition Tex Coord node](https://dev.epicgames.com/community/api/documentation/image/e78eaf72-f87c-42e8-9492-ff136ab930ae)

| **UV** | Regular UVs normalized for each mesh partition sections |
| --- | --- |
| **UV [unit]** | The UVs in 3D units, if a section is 100cm the UVs will go from 0 to 100 instead from 0 to 1. |

## Reading Weight Channels in Material

A common use case is to read mesh partition weight channels as defined in the mesh partition definition. Proceed as follows:

1. Connect the **Mesh Partition Resource** node output to the **Mesh Partition Channel Sample** node input. ![Connect nodes](https://dev.epicgames.com/community/api/documentation/image/d847b2ba-21ad-40d7-9096-728b1bcd979d)
2. You can now read the channel of your choice, in this example the Gravel channel. ![Reading the Gravel channel](https://dev.epicgames.com/community/api/documentation/image/9e66979b-05d6-49c2-af64-dc55a63c0fce)
3. You can then use that channel to create various material effects, for example blending material attributes. ![Blending Material attributes using the output](https://dev.epicgames.com/community/api/documentation/image/79805a4b-7b75-4cfd-a51f-40da0177aa20)
