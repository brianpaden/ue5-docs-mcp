# Get Connection

> Source: https://dev.epicgames.com/documentation/en-us/unreal-engine/node-reference/ControlRig/GetConnection

> Application Version: 5.8

### Description

Returns the resolved item of the connector.

### Information

|  |  |
| --- | --- |
| Plugin | [ControlRig](https://dev.epicgames.com/documentation/unreal-engine/API/PluginIndex/ControlRig?application_version=5.8) |
| Category | Modules |
| Tags | Connector,GetResolved,Target,Resolve |
| Type | [FRigUnit\_ResolveConnector](https://dev.epicgames.com/documentation/unreal-engine/API/Plugins/ControlRig/FRigUnit_ResolveConnector?application_version=5.8) |

### Inputs

| Name | Description | Permitted Types | Default Value |
| --- | --- | --- | --- |
| Connector | The key of the connector to resolve | [Rig Element Key](https://dev.epicgames.com/documentation/unreal-engine/API/Plugins/ControlRig/FRigElementKey?application_version=5.8) | (Type=Connector,Name="") |
| SkipSocket | If the connector is resolved to a socket the node will return the socket's direct parent (skipping it). | [bool](https://dev.epicgames.com/documentation/unreal-engine/API/Runtime/Core?application_version=5.8) | False |

### Outputs

| Name | Description | Permitted Types | Default Value |
| --- | --- | --- | --- |
| Result | The resulting item the connector is resolved to | [Rig Element Key](https://dev.epicgames.com/documentation/unreal-engine/API/Plugins/ControlRig/FRigElementKey?application_version=5.8) |  |
| bIsConnected | Returns true if the connector is resolved to a target. | [bool](https://dev.epicgames.com/documentation/unreal-engine/API/Runtime/Core?application_version=5.8) |  |
