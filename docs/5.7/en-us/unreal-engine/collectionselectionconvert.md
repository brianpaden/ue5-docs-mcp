# CollectionSelectionConvert

> Source: https://dev.epicgames.com/documentation/en-us/unreal-engine/node-reference/Dataflow/CollectionSelectionConvert

> Application Version: 5.8

### Description

CollectionSelectionConvert (v2)

Converts Vertex/Face/Transform selection into Vertex/Face/Transform selection
Supported groups: Transform/Vertices/Faces/Geometry/Curves

Input(s) :
Collection [Intrinsic] - GeometryCollection for the selection
Selection [Intrinsic] - Vertex/Face/Transform selection to convert. To set the selection type rt mouse click on the Selection output

Output(s):
Collection [Passthrough] - GeometryCollection for the selection
Selection [Passthrough] - Vertex/Face/Transform selection to convert. To set the selection type rt mouse click on the Selection output

### Information

|  |  |
| --- | --- |
| Module | [GeometryCollectionNodes](https://dev.epicgames.com/documentation/unreal-engine/API/Plugins/GeometryCollectionNodes?application_version=5.8) |
| Category | GeometryCollection|Selection |
| Type | [FCollectionSelectionConvertDataflowNode\_v2](https://dev.epicgames.com/documentation/unreal-engine/API/Plugins/GeometryCollectionNodes/FCollectionSelectionConvertDataf-_1?application_version=5.8) |

### Parameters

| Name | Description | Permitted Types | Default Value |
| --- | --- | --- | --- |
| bAllElementsMustBeSelected | If true then for converting vertex/face selection to transform selection all vertex/face must be selected for selecting the associated transform | [bool](https://dev.epicgames.com/documentation/unreal-engine/API/Runtime/Core?application_version=5.8) | False |

### Inputs

| Name | Description | Permitted Types | Default Value |
| --- | --- | --- | --- |
| Collection | GeometryCollection for the selection | [FManagedArrayCollection](https://dev.epicgames.com/documentation/unreal-engine/API/Runtime/Chaos/FManagedArrayCollection?application_version=5.8) | () |
| Selection | Vertex/Face/Transform selection to convert. To set the selection type rt mouse click on the Selection output | [FDataflowSelectionTypes](https://dev.epicgames.com/documentation/unreal-engine/API/Runtime/DataflowCore/FDataflowSelectionTypes?application_version=5.8) | (Value=()) |

### Outputs

| Name | Description | Permitted Types | Default Value |
| --- | --- | --- | --- |
| Collection | GeometryCollection for the selection | [FManagedArrayCollection](https://dev.epicgames.com/documentation/unreal-engine/API/Runtime/Chaos/FManagedArrayCollection?application_version=5.8) |  |
| Selection | Vertex/Face/Transform selection to convert. To set the selection type rt mouse click on the Selection output | [FDataflowSelectionTypes](https://dev.epicgames.com/documentation/unreal-engine/API/Runtime/DataflowCore/FDataflowSelectionTypes?application_version=5.8) |  |
