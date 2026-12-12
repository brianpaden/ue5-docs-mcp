# Transform From Spline (with UpVector)

> Source: https://dev.epicgames.com/documentation/en-us/unreal-engine/node-reference/ControlRig/TransformFromSplinewithUpVector

> Application Version: 5.8

### Description

Retrieves the transform from a given Spline and U value based on the given Up Vector and Roll

### Information

|  |  |
| --- | --- |
| Plugin | [ControlRigSpline](https://dev.epicgames.com/documentation/unreal-engine/API/PluginIndex/ControlRigSpline?application_version=5.8) |
| Category | Splines |
| Type | [FRigUnit\_TransformFromControlRigSpline](https://dev.epicgames.com/documentation/unreal-engine/API/Plugins/ControlRigSpline/FRigUnit_TransformFromControlRig-?application_version=5.8) |

### Inputs

| Name | Description | Permitted Types | Default Value |
| --- | --- | --- | --- |
| Spline | The spline to evaluate | [Control Rig Spline](https://dev.epicgames.com/documentation/unreal-engine/API/Plugins/ControlRigSpline/FControlRigSpline?application_version=5.8) | () |
| UpVector | The up-vector to use to build the transform's rotation | [Vector](https://dev.epicgames.com/documentation/unreal-engine/API/Runtime/Core?application_version=5.8) | (X=0.000000,Y=0.000000,Z=1.000000) |
| Roll | The roll to apply to the resulting rotation | [float](https://dev.epicgames.com/documentation/unreal-engine/API/Runtime/uLangCore?application_version=5.8) | 0.000000 |
| U | The U value along the spline to evaluate | [float](https://dev.epicgames.com/documentation/unreal-engine/API/Runtime/uLangCore?application_version=5.8) | 0.000000 |

### Outputs

| Name | Description | Permitted Types | Default Value |
| --- | --- | --- | --- |
| Transform | The resulting composed transform | [Transform](https://dev.epicgames.com/documentation/unreal-engine/API/Runtime/Core?application_version=5.8) |  |
