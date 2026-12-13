# MakeBox

> Source: https://dev.epicgames.com/documentation/en-us/unreal-engine/makebox

> Application Version: 5.8

MakeBox (v1) Make a box

### Description

MakeBox (v1)

Make a box

### Information

|  |  |
| --- | --- |
| Module | [GeometryCollectionNodes](https://dev.epicgames.com/documentation/unreal-engine/API/Plugins/GeometryCollectionNodes?application_version=5.8) |
| Category | Generators|Box |
| Type | [FMakeBoxDataflowNode](https://dev.epicgames.com/documentation/unreal-engine/API/Plugins/GeometryCollectionNodes/FMakeBoxDataflowNode?application_version=5.8) |

### Parameters

| Name | Description | Permitted Types | Default Value |
| --- | --- | --- | --- |
| DataType |  | [EMakeBoxDataTypeEnum](https://dev.epicgames.com/documentation/unreal-engine/API/Plugins/GeometryCollectionNodes/EMakeBoxDataTypeEnum?application_version=5.8) | Dataflow\_MakeBox\_DataType\_CenterSize |

### Inputs

| Name | Description | Permitted Types | Default Value |
| --- | --- | --- | --- |
| Min |  | [FVector](https://dev.epicgames.com/documentation/unreal-engine/API/Runtime/Core?application_version=5.8) | (X=0.000000,Y=0.000000,Z=0.000000) |
| Max |  | [FVector](https://dev.epicgames.com/documentation/unreal-engine/API/Runtime/Core?application_version=5.8) | (X=100.000000,Y=100.000000,Z=100.000000) |
| Center |  | [FVector](https://dev.epicgames.com/documentation/unreal-engine/API/Runtime/Core?application_version=5.8) | (X=0.000000,Y=0.000000,Z=0.000000) |
| Size |  | [FVector](https://dev.epicgames.com/documentation/unreal-engine/API/Runtime/Core?application_version=5.8) | (X=100.000000,Y=100.000000,Z=100.000000) |

### Outputs

| Name | Description | Permitted Types | Default Value |
| --- | --- | --- | --- |
| Box |  | [FBox](https://dev.epicgames.com/documentation/unreal-engine/API/Runtime/Core?application_version=5.8) |  |
