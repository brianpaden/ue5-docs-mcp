# X-Rite AxF as Substrate Materials

> Source: https://dev.epicgames.com/documentation/en-us/unreal-engine/xrite-axf-as-substrate-materials-in-unreal-engine

> Application Version: 5.8

Work with measured materials created with X-Rite tools (.axf files) by importing them as Substrate-based materials. The X-Rite **Pantora** plugin provides a way to work effectively with real-world material data by leveraging Substrate to enhance rendering of materials that feature clear coat, sheen, alpha transparency, displacement, and Parallax Occlusion Mapping.

X-Rite collaborated in the development of the Pantora plugin and Interchanges plugin to improve the usability of Substrate materials and achieve high visual fidelity. These plugins also address the limitations of Unreal Engine’s (UE) current AxF importer—which often produces overly complex material graphs and leads to suboptimal results.

The following workflows integrate directly with Pantora exports for ease of use. You can batch-export AxF materials and import them into UE with minimal setup, bridging material measurement, authoring, and real-time visualization.

## Download the Pantora Plugin

Download the **AxF Plugin for Unreal Engine v0.1.0** to export data used to create Substrate graphs. You can download the latest plugin version from the X-Rite site [here](https://www.xrite.com/service-support/downloads/p/pantora_unrealengine_plugin_0_1_0).

```json
{
  "type": "callout",
  "callout_type": "warning",
  "blocks": [
    {
      "type": "paragraph",
      "content": "The plugin has the following system requirements:",
      "settings": {
        "is_hidden": false
      }
    },
    {
      "type": "enhanced_list",
      "style": "unordered",
      "items": [
        [
          {
            "type": "paragraph",
            "content": "Windows 11",
            "settings": {
              "is_hidden": false
            }
          }
        ],
        [
          {
            "type": "paragraph",
            "content": "Unreal Engine 5.6 or later",
            "settings": {
              "is_hidden": false
            }
          }
        ]
      ],
      "settings": {
        "is_hidden": false
      }
    }
  ],
  "settings": {
    "is_hidden": false
  }
}
```

### Limitations

Currently the Pantora plugin only supports AxF’s **GGX SVBRDF** materials, including alpha transparency, displacement (where applicable), and the clear-coat and sheen extensions.

![An example of GGX SVBRDF materials supported materials.](https://dev.epicgames.com/community/api/documentation/image/e5ebcba4-9403-4010-a3ac-e01766a0084e)

_Supported GGX SVBRDF materials_

It also supports the **CPA2** representation, however, metal flakes (glints) are not available at this time.

![An example of the CPA2 supported materials.](https://dev.epicgames.com/community/api/documentation/image/44ccee5a-2e17-4a81-ba8e-92953e09e805)

_Supported CPA2 format._

```json
{
  "type": "callout",
  "callout_type": "alert",
  "blocks": [
    {
      "type": "paragraph",
      "content": "The legacy SVBRDF model based on the Ward BRDF isn't supported. Volumetric materials, defined by spectral scattering and absorption coefficients, are currently out of scope but may be considered in a future release.",
      "settings": {
        "is_hidden": false
      }
    }
  ],
  "settings": {
    "is_hidden": false
  }
}
```

## Pantora Set Up

The Pantora plugin must have specific project settings and plugins enabled in UE to create Substrate based materials.  Follow the steps below to enable the specific project settings and plugins to work with Pantora.

### Enable Substrate Settings

- From **Project Settings** enable the following **Substrate** settings. Without these settings you won't be able to import files using the Pantora plugin.

![An example of the necessary Substrate settings that need to be enabled: Substrate materials, Adaptive GBuffer, 4 Substrate Closure Per Pixel, Min of project's platform's closure count, 180 Bytes Per Pixel, Substrate Opaque material rough refraction, Substrate translucent material rough refraction, and Substrate advanced visualization shader.](https://dev.epicgames.com/community/api/documentation/image/da1f0879-e961-4cdc-8b30-a73d298061fe)

### Enable Engine Rendering Settings

- From **Project Settings** > **Engine - Rendering** enable **Order Independent Transparency**. This is necessary for materials that contain alpha, such as textiles and woven fabrics

![Enable the Engine - Rendering project setting Enable Order Independent Transparency experimental.](https://dev.epicgames.com/community/api/documentation/image/982d7584-aff1-44c2-9e20-cffe30a5bf10)

```json
{
  "type": "callout",
  "callout_type": "warning",
  "blocks": [
    {
      "type": "paragraph",
      "content": "When Order Independent Transparency isn't enabled, materials that make use of alpha transparency do not render correctly:",
      "settings": {
        "is_hidden": false
      }
    },
    {
      "type": "image",
      "image_id": 27008756,
      "caption": "",
      "alt_text": "An example of improperly rendered materials.",
      "image": {
        "id": 27008756,
        "file_name": "Proper Render Example.gif",
        "file_size": 7413048,
        "content_type": "image/gif",
        "created_at": "2026-08-25T13:02:08.041+00:00",
        "height": 720,
        "width": 662,
        "storage_key": "ae7ad691-5936-4ad8-8ce7-a516c4d33a65",
        "context": "documentation"
      },
      "storage_key": "ae7ad691-5936-4ad8-8ce7-a516c4d33a65",
      "context": "documentation",
      "width": null,
      "autoplay": false,
      "settings": {
        "is_hidden": false
      }
    }
  ],
  "settings": {
    "is_hidden": false
  }
}
```

### Enable the Interchange AxF Plugin

- From the **Edit** menu select **Plugins** > **Interchange AxF**.

![Image](https://dev.epicgames.com/community/api/documentation/image/d5db6303-ce11-4c36-8ff1-0e591c857080)

## Importing AxF Materials as Substrate Materials

Importing X-Rite AxF materials as Substrate-based materials provides a way of preserving the measured appearance of `.axf` files using UE’s native rendering architecture. GGX SVBRDF and CPA2 AxF material representations are necessary for an accurate reproduction of real-world materials such as automotive paints, textiles, leathers, and interior surfaces. AxF parameters map to curated Substrate master materials, ensuring compatibility with Lumen and Path Tracing.

Imported materials expose controls for scale, rotation, alignment, and triplanar projection, providing a way for fast adaptation to production assets while preserving physical characteristics. This replaces the legacy AxF importer’s complex graphs with standardized Substrate master materials, resulting in cleaner content, predictable performance, and consistent behavior across rendering paths and platforms.

### Using Pantora to Import Materials

To import AxF materials into UE, you’ll follow the basic workflow:

- Select and inspect your materials for import in Pantora.
- Export intermediary files along with textures as `.axf2ue`.
- Import `.axf2ue` files into UE.

![Image](https://dev.epicgames.com/community/api/documentation/image/7d34812d-24a7-4dd4-a030-7fd8c40a09c3)

```json
{
  "type": "callout",
  "callout_type": "alert",
  "blocks": [
    {
      "type": "paragraph",
      "content": "This plugin is different from the existing AXF Importer plugin that ships with Unreal Engine. If you import <code class=\"inline-code\">.axf</code> files directly into your project, you're using the wrong plugin and won't achieve the expected results using the workflows outlined in this document.",
      "settings": {
        "is_hidden": false
      }
    }
  ],
  "settings": {
    "is_hidden": false
  }
}
```

### Exporting .axf2ue Files from Pantora

1. Open the **Pantora** plugin.
2. Select **Export** from the project menu.
3. Select a set of materials for exporting.
4. Select a destination folder on your PC.
5. Select **Export** from the **Start Export** section (section 5) of the page.

![Image](https://dev.epicgames.com/community/api/documentation/image/24afbbe3-b313-4590-9f3b-e843d1e64bf8)

### Import .axf2ue Files in UE

To import the `.axf2ue` files into your project use one of the following methods:

- Drag and drop the `.axf2ue` files into the content browser.

- Click **Import** on the content Browser menu and select which materials to import.

![An example of importing AxF materials using the Import button on the content browser.](https://dev.epicgames.com/community/api/documentation/image/4793852d-b682-4ad3-8266-c2a4f680923b)

_Importing AxF materials_

```json
{
  "type": "callout",
  "callout_type": "note",
  "blocks": [
    {
      "type": "paragraph",
      "content": "While materials import, the Interchange dialog opens. Select <b>Import</b> to dismiss the dialog window.",
      "settings": {
        "is_hidden": false
      }
    },
    {
      "type": "image",
      "image_id": 27008760,
      "caption": "",
      "alt_text": "",
      "image": {
        "id": 27008760,
        "file_name": "Import Content (UE).png",
        "file_size": 26978,
        "content_type": "image/png",
        "created_at": "2026-08-25T13:24:17.663+00:00",
        "height": 500,
        "width": 688,
        "storage_key": "e79c95cd-9429-490c-ae6c-7112bbdac164",
        "context": "documentation"
      },
      "storage_key": "e79c95cd-9429-490c-ae6c-7112bbdac164",
      "context": "documentation",
      "width": 400,
      "settings": {
        "is_hidden": false
      }
    }
  ],
  "settings": {
    "is_hidden": false
  }
}
```

When the files successfully import, they appear in the content browser:

![An example of a successful import of .axf files.](https://dev.epicgames.com/community/api/documentation/image/3cb196a2-582c-41ea-a34a-8f21268a642f)

_Master materials_

### Batch Exporting .axf2ue Files

For automated workflows, use the command-line tool `AxF2Textures` to batch export `.axf` files to `.axf2ue` using the same export logic as Pantora.

```json
{
  "type": "callout",
  "callout_type": "tip",
  "blocks": [
    {
      "type": "paragraph",
      "content": "The command-line tool also supports the <b>Substrate Resource Exporter</b>, which prepares materials for UE's AxF import pipeline.",
      "settings": {
        "is_hidden": false
      }
    }
  ],
  "settings": {
    "is_hidden": false
  }
}
```

To export a material for UE:

- `AxF2Textures --in "Path/To/Material.axf" -t SubstrateResource`

The Substrate exporter supports an optional flag:

- `--approximate-carpaint-color-table`

This command approximates car paint color travel using two primary hues mapped to Substrate’s FlipFlop material node. It’s similar to selecting FlipFlop as the color table format in Pantora.

For full usage info, run:

- `AxF2Textures --help`

## AxF to Substrate Materials Conversion

UE doesn’t render raw AxF data directly. Instead, AxF shading model parameters and textures are fitted to the Substrate shading model during export from Pantora.

The UE plugin doesn’t perform additional fitting; it simply reads the parameters from the `.axf2ue` file and maps them to predefined Substrate master materials included with the Interchange plugin.

![Master Materials included with the Interchange AxF Content plugin](https://dev.epicgames.com/community/api/documentation/image/fa759caa-97b2-4737-874b-1bfafd6e9c25)

_Master Materials included with the Interchange AxF Content plugin_

![SVBRDF Substrate Graph](https://dev.epicgames.com/community/api/documentation/image/d7b86d58-00d8-48c7-add9-3dd06095966f)

_SVBRDF Substrate Graph_

![SVBRDF Substrate Material Instance](https://dev.epicgames.com/community/api/documentation/image/af576ae2-cfe6-4d08-a85e-e22e6c9756b7)

_SVBRDF Substrate Material Instance_

Unlike approaches that implement AxF shading models as custom shaders (for example, VRED or V-Ray), this method leverages Unreal’s standard Substrate system, ensuring compatibility with Path Tracing, VR, and other rendering platforms.

As a result, minor rendering discrepancies compared to Pantora’s reference rendering are expected, but the workflow benefits from full integration into Unreal Engine’s native rendering architecture.

### Special Features

#### Material Scale & Alignment

The materials provide utility features to change its scale, rotation, and option to triplanar projection.  It supports all map types that might be used by the imported material (albedo, roughness, normal, and so on.)

![AxF materials support all map types that might be used by the imported material (albedo, roughness, normal, and so on.)](https://dev.epicgames.com/community/api/documentation/image/a3255e3d-0bf7-41a1-93be-668510130e58)

_Map types_

#### Relief Mapping (Normal Map, Parallax Occlusion)

Normal Maps and POM are supported by the Interchange plugin.

![A material example utilizing Normal Maps and POM.](https://dev.epicgames.com/community/api/documentation/image/52e5cf48-b875-4db5-9359-9429326d4cda)

_Normal Map and Parallax Occlusion_

![An example of the Normal and Parallax Occlusion settings used in the material above.](https://dev.epicgames.com/community/api/documentation/image/e79e914e-0285-4440-9732-b7062fdedcab)

Nanite Displacement was deliberately avoided. Given the typical scale of these materials (~10 cm × 10 cm), Nanite Displacement would introduce unnecessary memory overhead and complexity for relatively small surface detail.

## Example Results

![Image](https://dev.epicgames.com/community/api/documentation/image/9608111c-72a7-4c3a-acac-e04df6450ee6)

![Image](https://dev.epicgames.com/community/api/documentation/image/903fbb5c-f239-4601-9fbe-5088fc67568c)

![Image](https://dev.epicgames.com/community/api/documentation/image/9082694f-2a48-4e03-81a8-07c9c651ff76)

![Image](https://dev.epicgames.com/community/api/documentation/image/0d4e92f6-8db2-4c52-aa82-9b30f14335d2)

![Image](https://dev.epicgames.com/community/api/documentation/image/0357d037-4e48-492d-9d98-de1677aa85ad)

![Image](https://dev.epicgames.com/community/api/documentation/image/63e2b19e-5e12-4897-b3dc-d19aa6456c81)

![Image](https://dev.epicgames.com/community/api/documentation/image/486baa60-6d6a-45b2-bd89-411e93ab8b6a)
