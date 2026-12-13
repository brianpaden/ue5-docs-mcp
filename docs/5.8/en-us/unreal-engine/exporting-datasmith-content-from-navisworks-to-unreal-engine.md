# Exporting Datasmith Content from Navisworks

> Source: https://dev.epicgames.com/documentation/en-us/unreal-engine/exporting-datasmith-content-from-navisworks-to-unreal-engine

> Application Version: 5.8

How to Export Datasmith Content from Autodesk Navisworks

## Exporting From the Ribbon Menu

Once you installed the **Datasmith Exporter Plugin for Navisworks**, you will have an **Unreal Datasmith** tab added to the ribbon menu at the top of the screen:

![Unreal Datasmith tab added to the ribbon menu](https://dev.epicgames.com/community/api/documentation/image/48f1ec20-6e5c-43e8-b014-3d0ae47eedf1)

Once you have hidden the elements that you do not want to export, follow the steps below to export your scene for Datasmith using the (`*.udatasmith`) filetype:

From the ribbon menu, click the Datasmith Export button to open the export panel:

![Datasmith exporter dialog box inside Navisworks](https://dev.epicgames.com/community/api/documentation/image/ae3bac27-32a9-4a09-bc38-2a0e0ea85951)

| Name | Description |
| --- | --- |
| Merge | Allows you to select the level of an object's tree at which elements are merged to create static meshes. See [Navisworks](using-datasmith-with-navisworks-in-unreal-engine.md) for more information. |
| Origin | Specify the origin point for the scene. This will become 0,0,0 inside the engine. |

Set the level of object merging and the origin point in the Export panel and then click the **Export** button.

![Saving the file](https://dev.epicgames.com/community/api/documentation/image/12520c0e-5857-45e8-add8-03e032bc1597)

Browse to the location where you want to save your exported file, set the File name, and click Save.

## Exporting With a Python Script

You can use a Python script to bulk export Datasmith content from Naviswork. You can try the example

```cpp
import sys

        import clr

        # Add location of Navisworks assembly dlls
        sys.path.append(r'C:\Program Files\Autodesk\Navisworks Manage 2022')

        # Add Navisworks assemblies
        clr.AddReference('Autodesk.Navisworks.Api')
        clr.AddReference('Autodesk.Navisworks.Automation')
```

<!-- truncated: 10 of 35 lines --> — see [source](exporting-datasmith-content-from-navisworks-to-unreal-engine.md)

## End Result

Your `.udatasmith` file should now be ready to try importing into Unreal Engine. See [Importing Datasmith Content into Unreal Engine](importing-datasmith-content-into-unreal-engine.md). If your data needs additional cleaning, merging, or other modifications during the import process, see .
