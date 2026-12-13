# PCG and Mesh Terrain

> Source: https://dev.epicgames.com/documentation/en-us/unreal-engine/pcg-and-mesh-terrain-in-unreal-engine

> Application Version: 5.8

An overview of how to use PCG with mesh terrain.

It is possible to read and write mesh partitions from a PCG graph. This can be powerful and opens up many possibilities. For example:

- Creating a custom erosion effect.
- Applying material effects automatically.
- Scattering assets using mesh partition weight channels.

Here is an example of a PCG graph used to apply an erosion effect on the mesh partition.

![PCG graph for mesh terrain erosion effect](https://dev.epicgames.com/community/api/documentation/image/a9807a49-70df-43ea-8a96-cb4291040f6f)

![PCG erosion effect in action](https://dev.epicgames.com/community/api/documentation/image/7de347c0-f615-4bde-83c8-4bb86dc8d9b6)

You can set the mesh partition **Query** and Write nodes to read the mesh up to a specific priority layer and then write back results to another specific layer.

![Query and Write nodes workflow](https://dev.epicgames.com/community/api/documentation/image/d3718cb4-9954-4352-b7c7-daa446286da7)

Best practice is to connect the same priority layer and sub-priority into both the mesh partition Query node and Write node. Avoid setting up the Query as inclusive by default, in order to avoid feedback loops with each graph generation.

![Inclusive setting for Query node](https://dev.epicgames.com/community/api/documentation/image/ecf290e7-9ce2-4a7a-98cf-dfaa2a393da8)

![PCG graph for mesh terrain](https://dev.epicgames.com/community/api/documentation/image/273abc41-38ff-4167-952a-447ea1e5252c)

## PCG Mesh Partition nodes

### Query

The mesh partition **Query** node loads the mesh partition surface geometry within the PCG volume. You can then sample it, or convert it to points using the ToPoint node. It can also get weight channels.

![Mesh partition Query node settings](https://dev.epicgames.com/community/api/documentation/image/4e5a2f2a-7b86-4476-922c-646f36f4f8d3)

### ToPoint

The ToPoint node converts mesh partition geometry surface from the mesh partition Query node into PCG points.

### Write

The mesh partition **Write** node writes back modifications done to mesh partition points. The number of points has to match the value provided by the mesh partition Query node. The original positions of the points, before any PCG operations, have to be stored in a FVector attribute (for example, SourcePositions). Alternatively, you can keep the original position unaltered in the Position attribute and modify the Destination Positions attribute instead.

![Mesh partition Write node settings](https://dev.epicgames.com/community/api/documentation/image/38ef359e-0e77-4b1e-9c94-59846c1ed128)

### Patch Instance Spawner

The mesh partition **Patch Instance Spawner** spawns patch instance modifiers from its input PCG points.

![Mesh partition Patch Instance Spawner node settings](https://dev.epicgames.com/community/api/documentation/image/88e06141-a082-4469-a3fc-50886ab8ad4e)

### Mesh Projection Instance Spawner

The mesh partition Mesh Projection Instance Spawner spawns mesh projection instance modifiers from its input PCG points.

![Mesh partition Mesh Projection Instance Spawner node settings](https://dev.epicgames.com/community/api/documentation/image/11d2b6cb-be8d-4c92-84f0-7fdb65f0436d)
