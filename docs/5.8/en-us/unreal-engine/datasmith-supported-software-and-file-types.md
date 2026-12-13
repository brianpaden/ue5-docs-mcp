# Datasmith Supported Software and File Types

> Source: https://dev.epicgames.com/documentation/en-us/unreal-engine/datasmith-supported-software-and-file-types

> Application Version: 5.8

Details all the third-party software applications and data formats that Datasmith works with.

Datasmith currently works with the software applications and file formats listed in the following table.

For each type of software or file format listed, the **Status** column uses the following icons to indicate the level of readiness you should expect:

| Icon | Meaning |
| --- | --- |
| ![Production-ready](https://dev.epicgames.com/community/api/documentation/image/24bb9cee-c75d-47c4-ad35-d81cb1fee434) | Production-ready. |
| ![Beta or Experimental](https://dev.epicgames.com/community/api/documentation/image/8d668e34-be61-4ccc-9cb9-05a4e7fb1ac1) | Beta or Experimental feature, shared with customers for testing and feedback. Expect changes, and we may deprecate functionality at our discretion. |

The **Workflow Type** indicates how you package the information from your design application:

- **Direct** means that the Datasmith Importer Plugin in Unreal Engine reads the application's file format directly.
- **Export** means that you need to export the content from your application to a specific file format before Datasmith can import it into Unreal Engine. You export the content using functionality that is already built into your application.
- **Export Plugin** means that you need to install a new plugin into your application in order to export your design data into the format that Datasmith imports into Unreal Engine.

The **Importer Plugin** column below tells you which Datasmith importer plugin you need to enable in your Unreal Engine Project to be able to import files of each type. For more information about this process, see [Importing Datasmith Content into Unreal Engine](importing-datasmith-content-into-unreal-engine.md)

> [!TIP]
> You can download all Datasmith exporter plugins from the [Datasmith exporter plugins](https://www.unrealengine.com/en-US/datasmith/plugins) page.

## Supported Applications

| Application | Support Level | Version | Workflow Type | Importer Plugin |
| --- | --- | --- | --- | --- |
| **3D ACIS** | ![Production-ready](https://dev.epicgames.com/community/api/documentation/image/c22f5f4c-75eb-42b2-bd0b-07b44fb421bc) | Up to 2023 | Direct | **CAD** |
| **3DEXCITE DELTAGEN** | ![Production-ready](https://dev.epicgames.com/community/api/documentation/image/af47a0b0-cce9-4bd8-b1c8-a6666e38a8ba) | 2017–2024 | Export (FBX only) | **FBX** |
| **ArcGIS CityEngine** | ![Production-ready](https://dev.epicgames.com/community/api/documentation/image/dd20fcd9-2500-4f46-a290-018b877780b5) | -- | Export Plugin | **Datasmith** |
| **Autodesk 3ds Max** | ![Production-ready](https://dev.epicgames.com/community/api/documentation/image/b640e52c-3a59-48f2-8afc-7e668f7cf0d4) | 2016–2026 | Export Plugin | **Datasmith** |
| **Autodesk Alias** | ![Production-ready](https://dev.epicgames.com/community/api/documentation/image/db53700c-ebed-4294-b6b3-875ba117c055) | Up to 2025 | Direct | **CAD** |
| **Autodesk AutoCAD** | ![Beta or Experimental](https://dev.epicgames.com/community/api/documentation/image/0132ba4e-6e53-4eee-bea5-c8f52972f289) | -- | Direct | **CAD** |
| **Autodesk Inventor** | ![Production-ready](https://dev.epicgames.com/community/api/documentation/image/3207cfa6-5a17-4185-a698-ab69c44d95ae) | Up to 2025 | Direct | **CAD** |
| **Autodesk Revit** | ![Production-ready](https://dev.epicgames.com/community/api/documentation/image/d9707f8a-4cd3-4f5d-8e8f-5a63f9c85d82) | 2016.3–2023\* | Export Plugin | **Datasmith** |
| **Autodesk Navisworks** | ![Production-ready](https://dev.epicgames.com/community/api/documentation/image/4a5a787e-1826-4897-a818-cdd5b00e3802) | 2019–2026 | Export Plugin | **Datasmith** |
| **Autodesk VRED** | ![Production-ready](https://dev.epicgames.com/community/api/documentation/image/27f6d248-3e9e-4385-92f1-e39caeca4278) | VRED Professional 2018–2026 | Export Plugin | **FBX** |
| **Dassault Systèmes CATIA V5** | ![Production-ready](https://dev.epicgames.com/community/api/documentation/image/ef1187d0-7536-479a-b5c9-7a5bd6c50268) | Up to V5\_6 R2024 | Direct | **CAD** |
| **Dassault Systèmes SOLIDWORKS** | ![Production-ready](https://dev.epicgames.com/community/api/documentation/image/052f5a51-c979-45f5-ab40-c6aba4cbefb7) | Up to 2025 | Export Plugin | **CAD** |
| **Dassault Systèmes SOLIDWORKS** | ![Beta or Experimental](https://dev.epicgames.com/community/api/documentation/image/f94ac75c-a8d3-4d79-910f-9e40ef11e4ea) | 2020–2025 | Direct | **Datasmith** |
| **Graphisoft Archicad** | ![Beta or Experimental](https://dev.epicgames.com/community/api/documentation/image/2bb09d93-95d1-488a-adf3-26523abc138a) | 23–28 | Export Plugin | **Datasmith** |
| **Maxon Cinema 4D** | ![Production-ready](https://dev.epicgames.com/community/api/documentation/image/288c9357-5060-4cbc-947a-d2cd7c3b8331) | -- | Direct | **C4D** |
| **McNeel Rhinoceros** | ![Production-ready](https://dev.epicgames.com/community/api/documentation/image/42bed1eb-2c54-4b57-9094-b684b6c1f30b) | up to 8 | Export Plugin | **Datasmith** |
| **McNeel Rhinoceros** | ![Production-ready](https://dev.epicgames.com/community/api/documentation/image/69be4d68-acf1-4431-bcbd-0fc0213be2b4) | up to 8 | Direct (`.3dm` files) | **Datasmith** |
| **PTC Creo (Pro/ENGINEER)** | ![Production-ready](https://dev.epicgames.com/community/api/documentation/image/9c8509bf-03b8-4b92-b0bd-ef8e895b77ca) | Pro/Engineer 19.0 to Creo 11.0 | Direct | **CAD** |
| **Siemens NX** | ![Production-ready](https://dev.epicgames.com/community/api/documentation/image/287752cd-f14c-4861-816b-4712e3a03164) | V11–V18, NX–NX12, NX1847–NX2412 | Direct | **CAD** |
| **Trimble SketchUp Pro** | ![Production-ready](https://dev.epicgames.com/community/api/documentation/image/ccaa8134-7f7c-4fca-aa3b-68374275ecec) | 2019–2025 | Export Plugin, DirectLink | **Datasmith** |

> [!NOTE]
> \* As of Unreal Engine 5.3, Autodesk now manages newer versions of the Revit exporter plugin and is shipped directly in Revit 2024+. UE still supports this plugin and you can get older versions of the plugin from the download page.

## Supported File Formats and Standards

| File Format or Standard Name | Support Level | Version | Workflow Type | Importer Plugin |
| --- | --- | --- | --- | --- |
| **3DXML** | ![Production-ready](https://dev.epicgames.com/community/api/documentation/image/59d0df0a-c795-4fce-9b0d-d40d0b79956b) | Up to V5-6 R2024 | Direct | **CAD** |
| **Industry Foundation Classes (IFC)** | ![Production-ready](https://dev.epicgames.com/community/api/documentation/image/28c2edd2-c78e-4779-aac7-487c00ee6588) | IFC2x Editions 2-4, 4x3 (Beta) | Direct | **CAD** |
| **Initial Graphics Exchange Specification (IGES)** | ![Production-ready](https://dev.epicgames.com/community/api/documentation/image/0937eff4-d2c1-4e37-901f-c0befe19bb49) | 5.1, 5.2, 5.3 | Direct | **CAD** |
| **JT Open** | ![Production-ready](https://dev.epicgames.com/community/api/documentation/image/6d8d9bf3-9be5-4d6b-b082-ed7d84396df6) | Up to 10.9 | Direct | **CAD** |
| **Parasolid (x\_t)** | ![Production-ready](https://dev.epicgames.com/community/api/documentation/image/b439050a-7812-489a-9752-875be16688ef) | up to 37.1 | Direct | **CAD** |
| **Siemens PLM XML** | ![Production-ready](https://dev.epicgames.com/community/api/documentation/image/4d9e4ec0-1c5b-41cc-a73d-8b415d507b22) | 7.0.3 and later (Compatible with TeamCenter 11 or later) | Direct | **CAD** |
| **STEP** | ![Production-ready](https://dev.epicgames.com/community/api/documentation/image/51d14e95-2138-471d-935e-7221de0713a5) | AP203, AP214, AP242 Ed2 and Ed3 | Direct | **CAD** |

### Export Plugins for macOS

Most **Export Plugins**, as well as all Datasmith importers in the Unreal Editor, are currently only available for Microsoft Windows platforms. As of Unreal Engine 4.27, we also support exporting from the following applications on macOS:

| Application | Supported Versions |
| --- | --- |
| Trimble SketchUp Pro | 2019–2025 |
| Graphisoft Archicad | 23–28 |
| McNeel Rhinoceros | 6, 7, 8 |

## Formats that Unreal Engine Supports Directly

Unreal Engine offers built-in support for importing and exporting FBX files.

These FBX-based workflows are optimized to support game requirements, which tend to be focused on working with individual objects. Datasmith, by contrast, brings in entire scenes, potentially containing thousands of objects, each with its materials, pivots, scale, hierarchy, and metadata, from a wide range of sources. However, you should feel free to use the FBX import pipeline if it suits your needs. For example, you might use it to import pieces of additional set dressing that you'll use to augment your Datasmith content in your Unreal Level.

For details, you can read about our [FBX Content Pipeline](fbx-content-pipeline.md).

## Backward Compatibility

Sometimes, we may need to change the Datasmith file format and the behavior of the importer plugins in order to add new features. We do not guarantee backward compatibility between all versions of Unreal Engine and all versions of the Datasmith export plugins. Although you may be able to import a `.udatasmith` file generated with an older version of an export plugin into a newer version of Unreal Engine, we do not recommend depending on it.

Always use the version of an export plugin that matches the Unreal Engine and Datasmith plugin versions that you need to use the exported file with. To get the most out of Datasmith, and to make sure you benefit from the latest fixes and features, we recommend always using the latest available version of Unreal Engine and the export plugins.
