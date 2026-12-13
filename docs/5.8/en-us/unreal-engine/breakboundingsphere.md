# BreakBoundingSphere

> Source: https://dev.epicgames.com/documentation/en-us/unreal-engine/breakboundingsphere

> Application Version: 5.8

BreakBoundingSphere (v1) Expands data of FSphere

### Description

BreakBoundingSphere (v1)

Expands data of FSphere

### Information

|  |  |
| --- | --- |
| Module | [GeometryCollectionNodes](https://dev.epicgames.com/documentation/unreal-engine/API/Plugins/GeometryCollectionNodes?application_version=5.8) |
| Category | Utilities|Sphere |
| Tags | Expand Radius Center Volume |
| Type | [FExpandBoundingSphereDataflowNode](https://dev.epicgames.com/documentation/unreal-engine/API/Plugins/GeometryCollectionNodes/FExpandBoundingSphereDataflowNod-?application_version=5.8) |

### Inputs

| Name | Description | Permitted Types | Default Value |
| --- | --- | --- | --- |
| BoundingSphere |  | [FSphere](https://dev.epicgames.com/documentation/unreal-engine/API/Runtime/Core?application_version=5.8) | (Center=(X=0.000000,Y=0.000000,Z=0.000000),W=0.000000) |

### Outputs

| Name | Description | Permitted Types | Default Value |
| --- | --- | --- | --- |
| Center |  | [FVector](https://dev.epicgames.com/documentation/unreal-engine/API/Runtime/Core?application_version=5.8) |  |
| Radius |  | [float](https://dev.epicgames.com/documentation/unreal-engine/API/Runtime/uLangCore?application_version=5.8) |  |
| Volume |  | [float](https://dev.epicgames.com/documentation/unreal-engine/API/Runtime/uLangCore?application_version=5.8) |  |
