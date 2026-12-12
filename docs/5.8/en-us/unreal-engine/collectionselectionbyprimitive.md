# CollectionSelectionByPrimitive

> Source: https://dev.epicgames.com/documentation/en-us/unreal-engine/node-reference/Dataflow/CollectionSelectionByPrimitive

> Application Version: 5.8

### Description

CollectionSelectionByPrimitive (v1)

Selects elements which are contained in a transformed box
Supported groups: Transform/Vertices/Faces/Geometry/Curves

Input(s) :
Collection [Intrinsic] - GeometryCollection for the selection
Primitive - Primitive used for the selection (Box, Sphere or Plane)
Transform - Transform for the primitive

Output(s):
Collection [Passthrough] - GeometryCollection for the selection
Selection - Output selection

### Information

|  |  |
| --- | --- |
| Module | [GeometryCollectionNodes](https://dev.epicgames.com/documentation/unreal-engine/API/Plugins/GeometryCollectionNodes?application_version=5.8) |
| Category | GeometryCollection|Selection |
| Tags | In BoundingBox Points Transformed |
| Type | [FCollectionSelectionByPrimitiveDataflowNode](https://dev.epicgames.com/documentation/unreal-engine/API/Plugins/GeometryCollectionNodes/FCollectionSelectionByPrimitiveD-?application_version=5.8) |

### Parameters

| Name | Description | Permitted Types | Default Value |
| --- | --- | --- | --- |
| bAllElementsMustBeSelected | If true then all elements must contained by the primitive (all vertices of a face, all vertices of a curve, etc.) | [bool](https://dev.epicgames.com/documentation/unreal-engine/API/Runtime/Core?application_version=5.8) | False |
| bPositiveSide | Select elements on positive side of the plane. Only used for selection by plane. | [bool](https://dev.epicgames.com/documentation/unreal-engine/API/Runtime/Core?application_version=5.8) | True |
| PlaneSize | DebugDraw / Plane size | [float](https://dev.epicgames.com/documentation/unreal-engine/API/Runtime/uLangCore?application_version=5.8) | 250.000000 |
| VertexPerEdge | DebugDraw / Vertex per edge | [int32](https://dev.epicgames.com/documentation/unreal-engine/API/Runtime/Core?application_version=5.8) | 5 |

### Inputs

| Name | Description | Permitted Types | Default Value |
| --- | --- | --- | --- |
| Collection | GeometryCollection for the selection | [FManagedArrayCollection](https://dev.epicgames.com/documentation/unreal-engine/API/Runtime/Chaos/FManagedArrayCollection?application_version=5.8) | () |
| Primitive | Primitive used for the selection (Box, Sphere or Plane) | [FDataflowPrimitiveTypes](https://dev.epicgames.com/documentation/unreal-engine/API/Runtime/DataflowCore/FDataflowPrimitiveTypes?application_version=5.8) | (Value=()) |
| Transform | Transform for the primitive | [FTransform](https://dev.epicgames.com/documentation/unreal-engine/API/Runtime/Core?application_version=5.8) | (Rotation=(X=0.000000,Y=0.000000,Z=0.000000,W=1.000000),Translation=(X=0.000000,Y=0.000000,Z=0.000000),Scale3D=(X=1.000000,Y=1.000000,Z=1.000000)) |

### Outputs

| Name | Description | Permitted Types | Default Value |
| --- | --- | --- | --- |
| Collection | GeometryCollection for the selection | [FManagedArrayCollection](https://dev.epicgames.com/documentation/unreal-engine/API/Runtime/Chaos/FManagedArrayCollection?application_version=5.8) |  |
| Selection | Output selection | [FDataflowSelectionTypes](https://dev.epicgames.com/documentation/unreal-engine/API/Runtime/DataflowCore/FDataflowSelectionTypes?application_version=5.8) |  |
