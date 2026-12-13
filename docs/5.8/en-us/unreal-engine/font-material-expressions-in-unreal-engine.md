# Font Material Expressions

> Source: https://dev.epicgames.com/documentation/en-us/unreal-engine/font-material-expressions-in-unreal-engine

> Application Version: 5.8

Material Expressions that sample and output font assets.

## FontSample

The **FontSample** expression enables you to sample the texture pages out of a font resource as regular 2D textures. The alpha channel of the font will contain the font outline value. Only valid font pages can be specified.

| Item | Description |
| --- | --- |
| Properties |  |
| **Font** | Holds the default font asset (from the **Content Browser**) to be held within the expression. |
| **Font Texture Page** | The current font texture page to be used as a part of the texture. |

![Font Sample Material Expression](https://d1iv7db44yhgxn.cloudfront.net/documentation/images/fe4fb0be-6f9b-4aeb-ba31-66cb94045553/font-sample-expression.png)

## FontSampleParameter

The **FontSampleParameter** expression provides a way to expose a font-based parameter in a Material Instance Constant, making it easy to use different fonts in different instances. The alpha channel of the font will contain the font outline value. Only valid font pages can be specified.

| Item | Description |
| --- | --- |
| Properties |  |
| **Parameter Name** | Specifies the name used to identify the parameter in instances of the Material and through code. |
| **Group** | Provides a way to organize parameter names into groups, or categories, within a MaterialInstanceConstant. All parameters within a Material that have the same Group property name will be listed underneath that category in the Instance Editor. |
| **Font** | Holds the default font asset (from the **Content Browser**) to be held within the expression. |
| **Font Texture Page** | The current font texture page to be used as a part of the texture. |

![Font Sample Parameter](https://d1iv7db44yhgxn.cloudfront.net/documentation/images/73b94d74-74e2-4d78-ba9e-d940a52fc2a3/font-parameter-expression.png)
