# SetExternalCollisionsFromPrimitive

> Source: https://dev.epicgames.com/documentation/en-us/unreal-engine/node-reference/Dataflow/SetExternalCollisionsFromPrimitive

> Application Version: 5.8

### Description

SetExternalCollisionsFromPrimitive (v1)
Experimental

Sets the ExternalCollisions attribute on each selected transform to a primitive shape
(sphere / box / capsule) auto-fitted to that bone's geometry bounds. Any existing
ExternalCollisions entry on the selected transforms is REPLACED.

Shapes written here flow through the same runtime path used by static-mesh-imported
primitive collisions: the GeometryCollection asset must have bImportCollisionFromSource
enabled for the simulation to consume them.

Empty/unconnected selection authors the shape on all rigid-leaf transforms.

Input(s) :
OptionalSelectionFilter - Transforms to author the shape on. If unconnected or empty, all rigid-leaf transforms are used.
Scale - Uniform multiplier applied to the auto-fitted shape extents. 1.0 = exact AABB fit; >1 pads out, <1 shrinks.

### Information

|  |  |
| --- | --- |
| Module | [GeometryCollectionNodes](https://dev.epicgames.com/documentation/unreal-engine/API/Plugins/GeometryCollectionNodes?application_version=5.8) |
| Category | GeometryCollection|Utilities |
| Type | [FSetExternalCollisionsFromPrimitiveDataflowNode](https://dev.epicgames.com/documentation/unreal-engine/API/Plugins/GeometryCollectionNodes/FSetExternalColl-?application_version=5.8) |

### Parameters

| Name | Description | Permitted Types | Default Value |
| --- | --- | --- | --- |
| Shape | Which primitive shape to author. Size is fitted automatically to each bone's geometry bounds. | [EPrimitiveCollisionShapeDataflowEnum](https://dev.epicgames.com/documentation/unreal-engine/API/Plugins/GeometryCollectionNodes/EPrimitiveCollisionShapeDataflow-?application_version=5.8) | Box |
| bAlignToPrincipalAxis | For Box and Capsule: orient the shape along the bone geometry's principal axes (PCA over vertices) for a tighter fit. Off = axis-aligned (AABB) fit. No effect on Sphere (rotation-invariant). | [bool](https://dev.epicgames.com/documentation/unreal-engine/API/Runtime/Core?application_version=5.8) | True |
| DebugDrawRenderSettings |  | [FDataflowNodeDebugDrawSettings](https://dev.epicgames.com/documentation/unreal-engine/API/Runtime/DataflowEngine/FDataflowNodeDebugDrawSettings?application_version=5.8) | (RenderType=Wireframe,bTranslucent=True,Color=(R=0.000000,G=1.000000,B=0.000000,A=1.000000),LineWidthMultiplier=2.000000) |

### Inputs

| Name | Description | Permitted Types | Default Value |
| --- | --- | --- | --- |
| Collection |  | [FManagedArrayCollection](https://dev.epicgames.com/documentation/unreal-engine/API/Runtime/Chaos/FManagedArrayCollection?application_version=5.8) | () |
| OptionalSelectionFilter | Transforms to author the shape on. If unconnected or empty, all rigid-leaf transforms are used. | [FDataflowTransformSelection](https://dev.epicgames.com/documentation/unreal-engine/API/Runtime/DataflowCore/FDataflowTransformSelection?application_version=5.8) | () |
| Scale | Uniform multiplier applied to the auto-fitted shape extents. 1.0 = exact AABB fit; >1 pads out, <1 shrinks. | [float](https://dev.epicgames.com/documentation/unreal-engine/API/Runtime/uLangCore?application_version=5.8) | 1.000000 |

### Outputs

| Name | Description | Permitted Types | Default Value |
| --- | --- | --- | --- |
| Collection |  | [FManagedArrayCollection](https://dev.epicgames.com/documentation/unreal-engine/API/Runtime/Chaos/FManagedArrayCollection?application_version=5.8) |  |
