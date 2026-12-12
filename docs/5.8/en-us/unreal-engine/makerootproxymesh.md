# MakeRootProxyMesh

> Source: https://dev.epicgames.com/documentation/en-us/unreal-engine/node-reference/Dataflow/MakeRootProxyMesh

> Application Version: 5.8

### Description

MakeRootProxyMesh (v1)

Create a RootProxyMesh object
(used by geometry collection assets)

Input(s) :
Mesh - mesh to use as a proxy
Transform - transform to use for the proxy, relative to the asset it will be used for

Output(s):
RootProxyMesh - mesh to use as a proxy

### Information

|  |  |
| --- | --- |
| Module | [GeometryCollectionNodes](https://dev.epicgames.com/documentation/unreal-engine/API/Plugins/GeometryCollectionNodes?application_version=5.8) |
| Category | GeometryCollection |
| Type | [FMakeRootProxyMeshDataflowNode](https://dev.epicgames.com/documentation/unreal-engine/API/Plugins/GeometryCollectionNodes/FMakeRootProxyMeshDataflowNode?application_version=5.8) |

### Inputs

| Name | Description | Permitted Types | Default Value |
| --- | --- | --- | --- |
| Mesh | mesh to use as a proxy | [TObjectPtr](https://dev.epicgames.com/documentation/unreal-engine/API/Runtime/Core/TObjectPtr?application_version=5.8)<[UStaticMesh](https://dev.epicgames.com/documentation/unreal-engine/API/Runtime/Engine/UStaticMesh?application_version=5.8)> | None |
| Transform | transform to use for the proxy, relative to the asset it will be used for | [FTransform](https://dev.epicgames.com/documentation/unreal-engine/API/Runtime/Core?application_version=5.8) | (Rotation=(X=0.000000,Y=0.000000,Z=0.000000,W=1.000000),Translation=(X=0.000000,Y=0.000000,Z=0.000000),Scale3D=(X=1.000000,Y=1.000000,Z=1.000000)) |
| OverrideMaterials |  | [TArray](https://dev.epicgames.com/documentation/unreal-engine/API/Runtime/Core/TArray?application_version=5.8)<[TObjectPtr](https://dev.epicgames.com/documentation/unreal-engine/API/Runtime/Core/TObjectPtr?application_version=5.8)<[UMaterialInterface](https://dev.epicgames.com/documentation/unreal-engine/API/Runtime/Engine/UMaterialInterface?application_version=5.8)>> |  |

### Outputs

| Name | Description | Permitted Types | Default Value |
| --- | --- | --- | --- |
| RootProxyMesh | mesh to use as a proxy | [FDataflowRootProxyMesh](https://dev.epicgames.com/documentation/unreal-engine/API/Plugins/GeometryCollectionNodes/FDataflowRootProxyMesh?application_version=5.8) |  |
