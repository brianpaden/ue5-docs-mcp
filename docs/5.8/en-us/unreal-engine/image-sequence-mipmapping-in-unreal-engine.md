# Image Sequence Mipmapping

> Source: https://dev.epicgames.com/documentation/en-us/unreal-engine/image-sequence-mipmapping-in-unreal-engine

> Application Version: 5.8

## Introduction

This document provides an overview of using mipmapping for image sequences.

```json
{
  "type": "callout",
  "callout_type": "tip",
  "blocks": [
    {
      "type": "paragraph",
      "content": "As of 5.1, you can use the <a data-document-id=\"3233255\" href=\"https://dev.epicgames.com/documentation/unreal-engine/convert-media-into-the-exr-format-with-the-process-exr-tool-in-unreal-engine?application_version=5.8\">Process EXR tool</a> to generate <code>.exr</code> files with the correct settings to use with the <a href=\"working-with-media/integrating-media/media-plate\\\">Media Plate Actor</a>",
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

## Mipmaps

Mipmaps are used in image sequences to reduce the amount of data loaded in.

Mipmaps are not imported into the Engine as a normal texture, therefore there will not be a UAsset created for the EXR mipmaps. Due to this behavior, the mip levels need to be generated manually before using them in the Engine. See [Using Nuke and Python Scripts to Create EXR Mipmaps](https://dev.epicgames.com/documentation/unreal-engine/image-sequence-mipmapping-in-unreal-engine?application_version=5.8) for how to generate your own mipmaps.

### Limitations

- Only EXR files are supported at this time.
- Anisotropic mips are not supported.
- Reduction of data loaded in is achieved by only loading the required mip levels.
- For GPU optimized streaming into Unreal, all EXR Image Sequences should be uncompressed.
- You will only get GPU acceleration for loading EXRs if they are uncompressed.
- All mip levels need to be either compressed or un-compressed. Having one level compressed and another uncompressed will break the chain.

## File Directory Structure

The mipmap file directory structure should look like this, which follows the Cineon naming convention and is the industry standard.

```json
{
  "type": "code_snippet",
  "description": "",
  "snippet_type": "cpp_programming",
  "title": "",
  "code_preview": "Smoke_Element/2048x2048/Smoke_Element.00001.exr\n\tSmoke_Element/1024x1024/Smoke_Element.00001.exr\n\tSmoke_Element/512x512/Smoke_Element.00001.exr",
  "lines_of_code": 3,
  "id": 232940,
  "url_signature": "eyJzbmlwcGV0X2lkIjoyMzI5NDAsInVybF9leHBpcmVzX2F0IjoiMjAyNi0xMi0wNlQwMjoyOTowOSswMDowMCJ9--7f586647f2a3c6a3a0701bea6226ea2b037aa14c858bc9c9db96b04ff845469d",
  "settings": {
    "is_hidden": false
  }
}
```

File and folder names must follow these rules:

- All folder names need to be a power of two, for example 1024x512.
- Mip level images should be named exactly the same as the source image.

## Editor Setup

To use the mipmap functionality, the `ImgMediaPlayback` component must be added to all objects that display the images. If the component is not present on an object, then the object will not be used in determining what mip levels should be used.

You can enable debugging with the following console command:

`ImgMedia.MipMapDebug 1`

This will display which mip level each image sequence is currently using.

## Mip Level Selection

Mip levels are selected based on an estimated pixel to texel density for each object displaying the image.

The camera position is used for these calculations, so fast moving cameras can introduce more errors in the estimation. Further work could improve the estimation and take camera movement into account.

The mip level selected can be manually adjusted with the **LODBias** setting on the `ImgMediaPlayback` component.

## Using Nuke and Python Scripts to Create EXR Mipmaps

Nuke and Python scripts are available to aid you in the auto-generation of your mip levels. Each script is available for both downloading and viewing on this page.

[nukeMipMap.py](https://d1iv7db44yhgxn.cloudfront.net/documentation/attachments/464f1fd3-0e7e-44ce-a865-27fbbca284c5/nukemipmap.zip) is a Python script you can run in [Nuke](https://www.foundry.com/products/nuke) that will set up the proper LOD generating tree.

- To use the script, select your EXR sequence, then set the number of mip levels desired.
- At the top of the script, select the read nodes you want to create mip maps for, and execute.
- All the necessary reformats and write nodes will be created for you in Nuke.
- All the necessary resolution folders for each mip render will be created for you.
- The paths of the mip renders will be based on the selected read node on execution.

nukeMipMap.py

```json
{
  "type": "code_snippet",
  "description": "",
  "snippet_type": "cpp_programming",
  "title": "",
  "code_preview": "# All sequences need to live in a folder named after the resolution of the images.\n\t# Example - D:/Perforce/EXR_Sequences/Smoke/2048x2048/\n\t            D:/Perforce/EXR_Sequences/Smoke/1024x1024/\n\t\t\t\tD:/Perforce/EXR_Sequences/Smoke/512x512/\n\n\t# For GPU optimized streaming into Unreal all Exr image Sequences should be uncompressed.\n\t# You will only Get GPU acceleration for loading Exr files if they are uncompressed.\n\t# For faster loading into Unreal, the uncompressed format is preferable.\n\t# All mip levels need to be either compressed or uncompressed. Having one level compressed and another uncompressed will break the chain.\n\t# All mip levels need to be named exactly the same as the source.\n",
  "lines_of_code": 98,
  "id": 232941,
  "url_signature": "eyJzbmlwcGV0X2lkIjoyMzI5NDEsInVybF9leHBpcmVzX2F0IjoiMjAyNi0xMi0wNlQwMjoyOTowOSswMDowMCJ9--603bbbc3fa5bebe84d3a82e373f33fa444292feee85d9e0a5cb0d63addf82dd4",
  "settings": {
    "is_hidden": false
  }
}
```

[Unreal\_ExrMipMap\_GenerationExample.nk](https://d1iv7db44yhgxn.cloudfront.net/documentation/attachments/8deba72f-020a-4bbf-a8f8-3470395d8dd4/unreal_exrmipmap_generationexample.zip) is an example Nuke script with a tree already created for you. It demonstrates what folder structure is required for the mipmapping to generate the proper LOD scaling and displays the write node configuration without compression.

Unreal\_ExrMipMap\_GenerationExample.nk

```json
{
  "type": "code_snippet",
  "description": "",
  "snippet_type": "cpp_programming",
  "title": "",
  "code_preview": "#! C:/Program Files/Nuke12.0v3/nuke-12.0.3.dll -nx\n\tversion 12.0 v3\n\tdefine_window_layout_xml {&lt;?xml version=&quot;1.0&quot; encoding=&quot;UTF-8&quot;?&gt;\n\t&lt;layout version=&quot;1.0&quot;&gt;\n\t\t&lt;window x=&quot;-1&quot; y=&quot;-8&quot; w=&quot;2560&quot; h=&quot;1377&quot; maximized=&quot;1&quot; screen=&quot;0&quot;&gt;\n\t\t\t&lt;splitter orientation=&quot;1&quot;&gt;\n\t\t\t\t&lt;split size=&quot;40&quot;/&gt;\n\t\t\t\t\t&lt;dock id=&quot;&quot; hideTitles=&quot;1&quot; activePageId=&quot;Toolbar.1&quot;&gt;\n\t\t\t\t\t&lt;page id=&quot;Toolbar.1&quot;/&gt;\n\t\t\t\t\t&lt;/dock&gt;\n",
  "lines_of_code": 175,
  "id": 232942,
  "url_signature": "eyJzbmlwcGV0X2lkIjoyMzI5NDIsInVybF9leHBpcmVzX2F0IjoiMjAyNi0xMi0wNlQwMjoyOTowOSswMDowMCJ9--6dfd261677868a550602407adba1d032ab0611b8b5a618e9d0579f3c30220132",
  "settings": {
    "is_hidden": false
  }
}
```

The generated image below displays an example screenshot of the `Unreal_ExrMipMap_GenerationExample.nk` script.

![Image](https://dev.epicgames.com/community/api/documentation/image/c02b0afc-70d5-4b77-a1e2-425d49ee76de)

[autoGenEXR\_mipmap.py](https://d1iv7db44yhgxn.cloudfront.net/documentation/attachments/b2d3c781-5627-42ce-bc40-7a85d704677b/autogenexr_mipmap.zip) is a script for users who do not have Nuke. This Python script will automatically create the necessary folders in addition to scaling and writing out the mip levels to the disk.

```json
{
  "type": "callout",
  "callout_type": "warning",
  "blocks": [
    {
      "type": "paragraph",
      "content": "In order for this script to work, you will need to install the following free python modules <a href=\"https://pypi.org/project/numpy/\">numpy</a>,<a href=\"https://pypi.org/project/opencv-python/\">opencv</a>, and <a href=\"https://pypi.org/project/pytest-shutil/\">shutil</a>.",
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

autoGenEXR\_mipmap.py

```json
{
  "type": "code_snippet",
  "description": "",
  "snippet_type": "cpp_programming",
  "title": "",
  "code_preview": "import os\n\tos.environ[&quot;OPENCV_IO_ENABLE_OPENEXR&quot;]=&quot;1&quot;\n\timport cv2 as cv\n\timport numpy as np\n\timport glob\n\timport shutil\n\n\tsetMipLevel = 3\n\tfileInDir = glob.glob(&quot;C:\\\\Users\\\\User\\\\Desktop\\\\smokeCards\\\\*.exr&quot;)\n\n",
  "lines_of_code": 65,
  "id": 232943,
  "url_signature": "eyJzbmlwcGV0X2lkIjoyMzI5NDMsInVybF9leHBpcmVzX2F0IjoiMjAyNi0xMi0wNlQwMjoyOTowOSswMDowMCJ9--aeb7780e313d0b20317397231952ea533b3866e8f59c08ac457d503aa3547e9f",
  "settings": {
    "is_hidden": false
  }
}
```
