# SimulationVelocityScaleConfig

> Source: https://dev.epicgames.com/documentation/en-us/unreal-engine/simulationvelocityscaleconfig

> Application Version: 5.8

SimulationVelocityScaleConfig (v1) Velocity scale properties configuration node.

### Description

SimulationVelocityScaleConfig (v1)

Velocity scale properties configuration node.

### Information

|  |  |
| --- | --- |
| Plugin | [ChaosClothAssetDataflowNodes](https://dev.epicgames.com/documentation/unreal-engine/API/PluginIndex/ChaosClothAssetDataflowNodes?application_version=5.8) |
| Category | Cloth |
| Tags | Cloth Simulation Velocity Scale Config |
| Type | [FChaosClothAssetSimulationVelocityScaleConfigNode](https://dev.epicgames.com/documentation/unreal-engine/API/Plugins/ChaosClothAssetDataflowNodes/FChaosClothAsset-_33?application_version=5.8) |

### Parameters

| Name | Description | Permitted Types | Default Value |
| --- | --- | --- | --- |
| VelocityScaleSpace | All vector properties on this node (e.g., Linear Velocity Scale, Max Linear Acceleration) will be evaluated in this space. | [EChaosSoftsSimulationSpace](https://dev.epicgames.com/documentation/unreal-engine/API/Runtime/Chaos/EChaosSoftsSimulationSpace?application_version=5.8) | ReferenceBoneSpace |
| LinearVelocityScale | The amount of linear velocities sent to the local cloth space from the reference bone (the closest bone to the root on which the cloth section has been skinned, or the root itself if the cloth isn't skinned). This value will be clamped by "Max Velocity Scale". A velocity scale of > 1 will amplify the velocities from the reference bone. | [FVector3f](https://dev.epicgames.com/documentation/unreal-engine/API/Runtime/Core?application_version=5.8) | (X=0.750000,Y=0.750000,Z=0.750000) |
| bEnableLinearVelocityClamping | Enable linear velocity clamping. | [bool](https://dev.epicgames.com/documentation/unreal-engine/API/Runtime/Core?application_version=5.8) | False |
| MaxLinearVelocity | The maximum amount of linear velocity sent to the local cloth space from the reference bone (the closest bone to the root on which the cloth section has been skinned, or the root itself if the cloth isn't skinned). | [FVector3f](https://dev.epicgames.com/documentation/unreal-engine/API/Runtime/Core?application_version=5.8) | (X=1000.000000,Y=1000.000000,Z=1000.000000) |
| bEnableLinearAccelerationClamping | Enable linear acceleration clamping. | [bool](https://dev.epicgames.com/documentation/unreal-engine/API/Runtime/Core?application_version=5.8) | False |
| MaxLinearAcceleration | The maximum amount of linear acceleration sent to the local cloth space from the reference bone (the closest bone to the root on which the cloth section has been skinned, or the root itself if the cloth isn't skinned). | [FVector3f](https://dev.epicgames.com/documentation/unreal-engine/API/Runtime/Core?application_version=5.8) | (X=60000.000000,Y=60000.000000,Z=60000.000000) |
| AngularVelocityScale | The amount of angular velocities sent to the local cloth space from the reference bone (the closest bone to the root on which the cloth section has been skinned, or the root itself if the cloth isn't skinned). This value will be clamped by "Max Velocity Scale". A velocity scale of > 1 will amplify the velocities from the reference bone. | [float](https://dev.epicgames.com/documentation/unreal-engine/API/Runtime/uLangCore?application_version=5.8) | 0.750000 |
| bEnableAngularVelocityClamping | Enable angular velocity clamping. | [bool](https://dev.epicgames.com/documentation/unreal-engine/API/Runtime/Core?application_version=5.8) | False |
| MaxAngularVelocity | The maximum amount of angular velocity sent to the local cloth space from the reference bone (the closest bone to the root on which the cloth section has been skinned, or the root itself if the cloth isn't skinned). | [float](https://dev.epicgames.com/documentation/unreal-engine/API/Runtime/uLangCore?application_version=5.8) | 200.000000 |
| bEnableAngularAccelerationClamping | Enable angular acceleration clamping. | [bool](https://dev.epicgames.com/documentation/unreal-engine/API/Runtime/Core?application_version=5.8) | False |
| MaxAngularAcceleration | The maximum amount of angular acceleration sent to the local cloth space from the reference bone (the closest bone to the root on which the cloth section has been skinned, or the root itself if the cloth isn't skinned). | [float](https://dev.epicgames.com/documentation/unreal-engine/API/Runtime/uLangCore?application_version=5.8) | 12000.000000 |
| MaxVelocityScale | Clamp on Linear and Angular Velocity Scale. The final velocity scale (e.g., including contributions from blueprints) will be clamped to this value. | [float](https://dev.epicgames.com/documentation/unreal-engine/API/Runtime/uLangCore?application_version=5.8) | 1.000000 |
| FictitiousForcesModel | Fictitious forces model. Decide how fictitious forces (e.g. centrifugal force) are applied to the simulation. | [EChaosClothingSimulationSolverFictitiousForcesModel](https://dev.epicgames.com/documentation/unreal-engine/API/Plugins/ChaosCloth/EChaosClothingSimulationSolverFi-?application_version=5.8) | FullScale |
| FictitiousAngularScale | The portion of the angular velocity that is used to calculate the strength of all fictitious forces (e.g. centrifugal force). In Legacy model, this parameter is only having an effect on the portion of the reference bone's angular velocity that has been removed from the simulation via the Angular Velocity Scale parameter. This means it has no effect when AngularVelocityScale is set to 1 and Angular Velocity and Acceleration clamps are disabled, in which case the cloth is simulated with full world space angular velocities and subjected to the true physical world inertial forces. In FullScale model, this parameter has also an effect when the cloth is simulated with full world space angular velocities, and isn't affected by the Angular Velocity Scale parameter. Values range from 0 to 2, with 0 showing no centrifugal effect, 1 full centrifugal effect, and 2 an overdriven centrifugal effect. | [float](https://dev.epicgames.com/documentation/unreal-engine/API/Runtime/uLangCore?application_version=5.8) | 1.000000 |

### Inputs

| Name | Description | Permitted Types | Default Value |
| --- | --- | --- | --- |
| Collection |  | [FManagedArrayCollection](https://dev.epicgames.com/documentation/unreal-engine/API/Runtime/Chaos/FManagedArrayCollection?application_version=5.8) | () |

### Outputs

| Name | Description | Permitted Types | Default Value |
| --- | --- | --- | --- |
| Collection |  | [FManagedArrayCollection](https://dev.epicgames.com/documentation/unreal-engine/API/Runtime/Chaos/FManagedArrayCollection?application_version=5.8) |  |
