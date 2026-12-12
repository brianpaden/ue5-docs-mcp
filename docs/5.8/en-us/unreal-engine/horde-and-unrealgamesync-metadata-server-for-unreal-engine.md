# Horde and UnrealGameSync Metadata Server

> Source: https://dev.epicgames.com/documentation/en-us/unreal-engine/horde-and-unrealgamesync-metadata-server-for-unreal-engine

> Application Version: 5.8

UnrealGameSync (**UGS**) is a tool designed to simplify syncing from Perforce, supporting retrieval of pre-built editor binaries for artists or correctly versioning the local build so engineers can modify content. It is a convenient hub for surfacing build health, flagging issues, and scripting common workflow tasks outside Unreal Editor.

For more information on UGS, see the [UnrealGameSync](https://dev.epicgames.com/documentation/unreal-engine/unreal-game-sync-ugs-for-unreal-engine?application_version=5.8) docs.

Horde includes an updated version of the legacy MetadataServer IIS web app that ships alongside UGS, integrating seamlessly with Horde's CI functionality.

## Configuration

To configure UnrealGameSync to source data from Horde, add the following lines in the `UnrealGameSync.ini` config file:

```
[Default]
ApiUrl=https://{{ HORDE_SERVER_URL }}/ugs
```

This config file can be in a project-specific location (e.g. `{{ PROJECT_DIR }}/Build/UnrealGameSync.ini`) or in a location that applies to all projects in a stream (e.g. `{{ ENGINE_DIR }}/Programs/UnrealGameSync/UnrealGameSync.ini`).
