# glTF Support in Unreal Engine

> Source: https://dev.epicgames.com/documentation/en-us/unreal-engine/gltf-file-format-support-in-unreal-engine

> Application Version: 5.8

**GL Transmission Format (glTF™)** is an extensible, open-standard file format developed and maintained by Khronos Group. It is designed to create compact files that load quickly, and represent scenes completely. The glTF format is used to share rich 3D content between a wide variety of applications, including Unreal Engine, Twinmotion, and Fab, which can import and export glTF content.

## Supported glTF Specification

The Unreal Engine glTF exporter supports the glTF 2.0 specification. In this documentation, "glTF" refers specifically to glTF 2.0.

glTF 2.0 is more run-time independent than previous versions. It relies only on well-established physically-based rendering (PBR) workflows. Much of the glTF software ecosystem supports glTF 2.0 exclusively.

## glTF File Formats

You can import and export the following glTF formats:

```json
{
  "type": "include",
  "excerpt_id": 2916,
  "excerpt_assignment_id": 3769,
  "blocks": [
    {
      "type": "enhanced_table",
      "widths": null,
      "rows": [
        [
          [
            {
              "type": "enhanced_table_header",
              "content": "Format",
              "settings": {
                "is_hidden": false
              }
            }
          ],
          [
            {
              "type": "enhanced_table_header",
              "content": "Description",
              "settings": {
                "is_hidden": false
              }
            }
          ]
        ],
        [
          [
            {
              "type": "paragraph",
              "content": "JSON <code>.gltf</code>",
              "settings": {
                "is_hidden": false
              }
            }
          ],
          [
            {
              "type": "paragraph",
              "content": "Includes the following elements, saved separately in a directory you specify:",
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
                    "content": "<strong>Full scene description:</strong>  saved as a JSON-formatted, human-readable UTF-8 text file with the <code>.gltf</code> extension.",
                    "settings": {
                      "is_hidden": false
                    }
                  }
                ],
                [
                  {
                    "type": "paragraph",
                    "content": "<strong>Texture files:</strong> saved to the format you specify, <code>.png</code>, <code>.jpeg</code>, and so on.",
                    "settings": {
                      "is_hidden": false
                    }
                  }
                ],
                [
                  {
                    "type": "paragraph",
                    "content": "<strong>Binary data files:</strong> saved separate files with a <code>.bin</code> file extension.",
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
          ]
        ],
        [
          [
            {
              "type": "paragraph",
              "content": "Binary <code>.glb</code>",
              "settings": {
                "is_hidden": false
              }
            }
          ],
          [
            {
              "type": "paragraph",
              "content": "Combines the full scene description, all binary data, and all textures into a single self-contained binary file.",
              "settings": {
                "is_hidden": false
              }
            }
          ]
        ]
      ],
      "settings": {
        "is_hidden": false
      }
    }
  ],
  "excerpt_hash_id": "A1rl",
  "settings": {
    "is_hidden": false
  }
}
```

## glTF Extensions

It is impossible for a format like glTF to support every feature of every game engine by default. Instead you can extend the glTF base model with extensions that provide support for specific features (see [About glTF Extensions](https://github.com/KhronosGroup/glTF/blob/main/extensions/README.md#about-gltf-extensions), in the glTF GitHub repository, for more information).

Each glTF extension has a unique name. These names allow applications to identify all of the extensions that a glTF file requires, regardless of whether the application supports all of those extensions.

Every extension name has a prefix that indicates how well-supported the extension is:

| Prefix | Support | Description |
| --- | --- | --- |
| KHR | Khronos ratified | Broadly supported. The KHR prefix is reserved for Kronos ratified extensions. |
| EXT | Multi-vendor | Supported by more than one vendor (a company or application). |
| Various | Vendor | Supported primarily by one vendor (a company or application). Use a vendor-specific registered prefix such as `ADOBE` or `MSFT`. Other companies or applications might support these extensions, but it's not guaranteed. |

### Extension Limitations

Not all applications implement every glTF extension. If an application does not support an extension, it might be able to load and show parts of the glTF file that do not use that extension. However, if the glTF file explicitly requires the extension, the application cannot load the file.

### Extensions Supported by the Unreal Engine glTF Exporter

To support many of Unreal Engine's features the glTF exporter implements the following extensions. You can toggle any of them on and off using various settings in the glTF export options. For details, see the [glTF Export Options Reference](https://dev.epicgames.com/documentation/unreal-engine/exporting-unreal-engine-content-to-gltf?application_version=5.8)

#### Khronos Extensions

| Extension | Provides support for |
| --- | --- |
| [**KHR\_lights\_punctual**](https://github.com/KhronosGroup/glTF/tree/main/extensions/2.0/Khronos/KHR_lights_punctual) | Point, spot, and directional lights |
| [**KHR\_materials\_unlit**](https://github.com/KhronosGroup/glTF/tree/main/extensions/2.0/Khronos/KHR_materials_unlit) | Materials that use the Unlit shading model |
| [**KHR\_materials\_clearcoat**](https://github.com/KhronosGroup/glTF/tree/main/extensions/2.0/Khronos/KHR_materials_clearcoat) | Materials that use the Clear Coat shading model |
| [**KHR\_materials\_variants**](https://github.com/KhronosGroup/glTF/tree/main/extensions/2.0/Khronos/KHR_materials_variants) | Compact multiple Material variants per Asset |
| [**KHR\_mesh\_quantization**](https://github.com/KhronosGroup/glTF/tree/main/extensions/2.0/Khronos/KHR_mesh_quantization) | Reducing the size and precision of vertex data |
| [**KHR\_texture\_transform**](https://github.com/KhronosGroup/glTF/tree/main/extensions/2.0/Khronos/KHR_texture_transform) | Tiling and mirroring texture coordinates |
