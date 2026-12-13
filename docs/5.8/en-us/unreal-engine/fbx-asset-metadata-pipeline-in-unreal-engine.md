# FBX Asset Metadata Pipeline

> Source: https://dev.epicgames.com/documentation/en-us/unreal-engine/fbx-asset-metadata-pipeline-in-unreal-engine

> Application Version: 5.8

Describes how to get custom user-defined attributes into Unreal Engine through FBX, and how to work with them in the Unreal Editor using Blueprints and Python.

As the size and complexity of real-time 3D productions increases, and as the number of tools that make up a modern production pipeline continues to grow, adding intelligent automation to increase artist efficiency becomes ever more critical. This intelligent automation typically relies heavily on metadata: custom-defined properties about your Assets that give them meaning within your project.

An artist or creator adds metadata properties in one application, typically where the Asset is first created. The metadata then stays associated with that Asset, and applications farther down the pipeline can read that metadata and use it to make decisions about how to process or handle that Asset.

In the Unreal Editor, you can set and retrieve metadata keys and values for your Assets using Blueprints or Python scripting, as explained on the [Asset Metadata](asset-metadata-in-unreal-engine.md) page. This can help you with any asset management operations you carry out solely within the context of your project.

However, the real value of having metadata on Assets typically lies in interoperability with external applications, and in the ability to create larger Asset management pipelines that span multiple applications. To this end, the Unreal Engine FBX Importer brings in certain kinds of Asset metadata from FBX files and makes that metadata available inside the Unreal Editor.

> [!NOTE]
> Because this metadata is assigned to the Assets in your Project, you can't access it directly in your runtime gameplay code. It is intended primarily for use in the Unreal Editor, for scripting Asset management operations.

## Metadata Sources

When you import an FBX file into Unreal Engine, the importer reads any `FbxProperty` values attached to the objects in that file and attaches them to the Unreal Assets it creates as a dictionary or map of tag-value pairs.

The following applications are known to support exporting custom user-defined metadata to FBX files through this `FbxProperty` system.

### Autodesk Maya

To create metadata for an Asset in Maya, add extra custom attributes to the object. For details on how to do this, see the [Maya Help](http://help.autodesk.com/view/MAYAUL/2018/ENU/?guid=GUID-C7385EC4-74E1-4F6E-8C9D-60F5CCDA7994).

Your custom attributes should show up in the Maya **Attribute Editor**, in the object's **Extra Attributes** list. For example, this object has two custom attributes created for it: one string property and one numeric property:

![Metadata in Maya Custom Attributes](https://dev.epicgames.com/community/api/documentation/image/25e54043-5c6b-468c-a5e9-3fd41df985de)

### Autodesk 3ds Max

To create metadata for an Asset in 3ds Max, add it to the **User Defined** tab of the **Object Properties** dialog:

![Metadata in 3ds Max User Defined Properties](https://dev.epicgames.com/community/api/documentation/image/059b8fa2-3dcc-4acd-9f5b-d3d93aabe933)

> [!NOTE]
> Currently metadata from 3ds Max is imported as a single string that contains the complete contents of the **User Defined** text box, which you can access in the `FBX.UDP3DSMAX` metadata tag. You will likely need to split this string value yourself when you read it in your Unreal Editor Python or Blueprint script.
>
> ![3ds Max metadata in Unreal Engine](https://dev.epicgames.com/community/api/documentation/image/9b342667-6e6e-4705-8573-6f5fef82f8a0)

## Metadata After Import

There are a couple of things you need to know about how your Asset metadata appears in Unreal Engine.

- All metadata keys and values are stored as strings in Unreal Engine, regardless of their original type when set in an external application. For example, if you set a metadata value in Mayaas a number like `22`, this will be a string that contains the value "22" when you read it back in a script within Unreal Engine. If you need the values to be numbers, use a Blueprint conversion node like **Utilities > String > String to Int** or **String to Float**, or a built-in Python string parsing functions like `int()` or `float()`.
- If you create tag names with spaces in your source application, the spaces will be removed by FBX.
- Typically, tag names have a prefix that indicates the source of the value. For Assets imported through FBX, this prefix is **FBX**. Other applications or plugins may use other prefixes. For example, the Unreal Engine Shotgun integration uses the prefix **SG**.
- When you work with Skeletal Meshes, you may be able to assign different metadata values to each separate bone in the skeleton. In this case, the FBX import process still assigns all the metadata values to the Skeletal Mesh Asset, but it includes the bone names in the prefixes of the metadata tag names so that you can distinguish the values that apply to each individual bone. For example, on a Skeletal Mesh you may see tags similar to **FBX.Right\_Arm.tag\_name** and **FBX.Right\_Hand.tag\_name**.

So, for example, a tag that you create in Maya with the name **Created By** is available in Unreal Engine as **FBX.CreatedBy**.

> [!TIP]
> For more information on how to use this imported metadata in the Unreal Editor, see [Asset Metadata](asset-metadata-in-unreal-engine.md).
