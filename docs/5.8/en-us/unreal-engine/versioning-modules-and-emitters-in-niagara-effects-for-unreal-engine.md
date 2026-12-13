# Versioning Modules and Emitters in Niagara

> Source: https://dev.epicgames.com/documentation/en-us/unreal-engine/versioning-modules-and-emitters-in-niagara-effects-for-unreal-engine

> Application Version: 5.8

Niagara has a built-in versioning system for people that are creating their own custom modules and emitters.

## Overview

**Niagara** gives you the ability to create your own custom modules using **Niagara Scripts**. When you create your own module, you may want to roll that module out to a team, or use it in many projects. As you iterate on a module to add or improve functionality, you want to make sure that you don't break existing assets that already use those modules.

For custom modules that do not use versioning, the default behavior is that changes are pushed directly to assets that use this module. In contrast, enabling versioning means that users will need to manually upgrade to new versions of that module when they become available.

For this reason, you can now create versions of modules directly within Niagara. This is not intended to replace a version control system such as Git or Perforce, but rather is an internal versioning system built directly into Niagara.

You can also save emitters as assets, then apply Niagara versioning to those emitters in the same way you would with Niagara scripts.

## Module Versioning

To enable versioning, first open up the module in the Script Editor. Any module can be opened by double-clicking on that module from the **System Overview** in the **Niagara Editor**, or by double-clicking the Niagara Script from the **Content Browser**.

On the toolbar, click the **Versioning** button.

![Versioning Button on the Toolbar of the Niagara Script Editor](https://dev.epicgames.com/community/api/documentation/image/65571f2f-4863-4e3d-8335-7189a6a63548)

_Versioning Button on the Toolbar of the Niagara Script Editor_

*Click image for full size.*

## Emitter Versioning

Like modules, you can also version an emitter for reuse in multiple projects. You must save your emitter as an asset to use this function. There are two ways to do this:

1. Create a new emitter: From the Content Browser, create a new Emitter asset by right-clicking then selecting **FX > Niagara Emitter**.
2. Convert an existing emitter: From inside a Niagara system, right-click on an emitter and select **Create Asset From This**.

From the emitter asset, you can then locate the **Versioning** button in the top toolbar to enable versioning. This works the same way that it does from a Niagara script asset.

![Versioning Button on the Toolbar of the Niagara Emitter Asset](https://dev.epicgames.com/community/api/documentation/image/8c73565e-5642-4239-953e-a760759bba64)

_Versioning Button on the Toolbar of the Niagara Emitter Asset_

*Click image for full size.*

## How to Enable Versioning

If this is your first time setting up versioning for this module, a popup dialog will appear. This dialog explains that after enabling versioning, any users of a module will need to upgrade to new versions manually when changes are made. Click **Enable Versioning** to accept.

![Enable Versioning](https://dev.epicgames.com/community/api/documentation/image/a185ae24-c51e-459c-8820-199a3d591431)

_Enable Versioning_

*Click image for full size.*

Now, you can edit the properties of your versions or create new versions.

## Version Details

Each version that you create has some version details for you to set.

![Version Details](https://dev.epicgames.com/community/api/documentation/image/42e79a30-0e10-4df5-ab24-a94eb5b7929a)

_Version Details_

*Click image for full size.*

| Parameter | Description |
| --- | --- |
| **Is Exposed Version** | Enable so this version also becomes the default for any time this module is used. Anyone using this module will be able to see this version in the version selector. |
| **Change Description** | Write some text to give clarity to users on what is new in this version. |
| **Is Visible in Version Select** | Enable to make this version available to users in the version selector. You can leave this unchecked when you are iterating and testing new versions of a module, but don't want anyone to have access to it yet. |

## Creating New Versions

To create a new version, from the **Niagara Script** view, click the **Versioning** button to open the panel. Click on **Add version**.

![Add New Version](https://dev.epicgames.com/community/api/documentation/image/2f61d990-7a33-41a0-a68c-c9840cd46ee5)

_Add New Version_

*Click image for full size.*

When you create a version, you first need to indicate whether it is a **major version** or a **minor version**. A minor version should be used for small changes that would not be a breaking change. A major version is for changes where, once you migrate to that version, you cannot migrate back to the old version without breaking the properties that have already been set up.

There is no internal difference between a minor and a major version, this is simply a language distinction to help users identify the risk involved in upgrading.

Select **New major version** or **New minor version** to continue. You can then set the **Version Details**. While you're working on setting up your new version, it's best to leave **Is Exposed Version** unchecked. You can also uncheck **Is Visible in Version Selector** if you don't want anyone to be aware that you're working on a new version. Once you're satisfied with your changes, you can enable these options to propagate them out.

Once you create a new version, you can close the window to return to the Niagara Script Editor. At any time, you can switch the active version that you are editing from the three-dots menu in the toolbar.

![Switch Active Version](https://dev.epicgames.com/community/api/documentation/image/bf6d124d-3394-40b4-9169-e7f6bf9bfad1)

_Switch Active Version_

*Click image for full size.*

## Using Different Versions

In the **Niagara Editor**, when you select a module in the stack that uses versioning, you will see a version selector icon in the **Selection** panel. If the module has versioning enabled, but there is no new version, the version icon shows up as grey.

![Version Information in Selection Panel](https://dev.epicgames.com/community/api/documentation/image/cc0370ae-e4ea-4956-b965-ef21084b228e)

_Version Information in Selection Panel_

*Click image for full size.*

As soon as a new minor version is available, the icon turns orange.

![New Minor Version Available](https://dev.epicgames.com/community/api/documentation/image/60943d26-d204-4477-8853-5df2774dc495)

_New Minor Version Available_

*Click image for full size.*

If a new major version is available, then there is also a message printed out notifying users of the new version.

![New Major Version Available](https://dev.epicgames.com/community/api/documentation/image/c9d14ce1-7865-4654-9a2e-f528aceade8e)

_New Major Version Available_

*Click image for full size.*

Any version description notes will show up in the Selection panel until dismissed.

![Version Upgrade Notes](https://dev.epicgames.com/community/api/documentation/image/35f46858-a356-4618-84a5-28894e64d199)

_Version Upgrade Notes_

*Click image for full size.*

At any time you can click on the version button in the Selection Panel to change from one version of the module to another. If you hover over the version number, you will see a tooltip with the description for that version.

![Change Versions in Selection Panel](https://dev.epicgames.com/community/api/documentation/image/cd6ccf82-ebe3-40c6-b600-fdcce0fd6616)

_Change Versions in Selection Panel_

*Click image for full size.*

When a new major version is available, you will also be informed by a warning icon in the Emitter stack. The warning icon shows up on the right side of the module, as well as the group that the module is in.

![New Major Version Warning Icon in Stack](https://dev.epicgames.com/community/api/documentation/image/56f3339c-155f-4eb6-8c99-26faa37969a7)

_New Major Version Warning Icon in Stack_

*Click image for full size.*

> [!WARNING]
> Once you switch to a new version of a module, it is not always possible to go back. It's a good idea to save your project first, then switch to the new version and validate that everything is working properly.

To switch to a new version, in the **System Overview**, select the custom module you want to update. Click the version switcher, then select the version you would like to use. If the new version is a major version, you can also upgrade to this version directly from the Selection panel by clicking on **Fix Issue**.

![Upgrade Version Using Fix Issue](https://dev.epicgames.com/community/api/documentation/image/e103a5f7-87fa-4394-a694-90f4d0ca9500)

_Upgrade Version Using Fix Issue_

*Click image for full size.*

## Python Integration

> [!WARNING]
> This feature is still experimental and may change in the future.

When you upgrade from one module version to another, the system will do its best to map the properties of the old version to the new version. However, if the desired outcome is not clear you might want to write your own upgrade script to tell the system how to properly upgrade the version. This will ensure that users don't have to redo all their work after upgrading.

To provide an update script, click the **Versioning** button on the Niagara Script toolbar to open the versioning panel. You will see a section of this panel called Scripting. By default, **Upgrade Script Execution** is set to **None**, meaning that you are not providing a script.

![Scripting Options in Versioning Window](https://dev.epicgames.com/community/api/documentation/image/2282fd89-51d3-4709-93d3-dd71772f35b5)

_Scripting Options in Versioning Window_

*Click image for full size.*

There are two ways to enter a script:

1. Copy and paste the text directly into the **Versioning** panel.
2. Link to an external asset.

### Direct Text Entry

To copy and paste directly, first click **Upgrade Script Execution** and select **Direct Text Entry**. You can now copy and paste your script into the field **Python Update Script**.

![Type Your Script in Direct Text Entry Field](https://dev.epicgames.com/community/api/documentation/image/86634e97-fc58-4d76-bf8c-aad009c39774)

_Type Your Script in Direct Text Entry Field_

*Click image for full size.*

### Adding an External Script

To link to an external script, first click **Upgrade Script Execution** and select **Script Asset**. You can now click the three dots menu to the right of the Script Asset field to browse to your script file.

![Upload a Script Asset](https://dev.epicgames.com/community/api/documentation/image/7d31e155-9efc-48bc-a939-52de1472cf84)

_Upload a Script Asset_

*Click image for full size.*

### Writing Python Scripts

You can use a python script if it's not clear from one version to another how the pre-existing Niagara script should map to the new one. For example, if the old version takes a bool input and the new version instead uses an enum that has more than two values, the upgrade script can map the existing bool input to two enum values. Here is an example script that does that:

Get bool input, set new input as enum

```cpp
flying = upgrade_context.get_old_input("Is Flying")

    if not flying.is_local_value():

        print("Is Flying input used a dynamic input that could not be transferred to the new Movement Mode input")

    elif flying.as_bool():

        upgrade_context.set_enum_input("Movement Mode", "Flying")
```

<!-- truncated: 9 of 13 lines --> — see [source](versioning-modules-and-emitters-in-niagara-effects-for-unreal-engine.md)

The `upgrade_context` variable is provided to the script and contains the old as well as the new inputs.

Calling `get_old_input(string input_name)` on it returns an input object you can use to get the current stack values. Similarly, you can use `set_XXX_input(string input_name, XXX value)` to provide a value for a new input.

Any `print()` calls you make will show up as warnings in the stack after the script is done.

For more in-depth documentation on what you can do with python in Unreal Engine, check out [Scripting the Editor using Python](setting-up-your-production-pipeline/scripting-and-automating-the-editor/Python/).

## Python API Listing

See below the Niagara Versioning object API. Click here for the full [Unreal Python API Documentation](https://docs.unrealengine.com/PythonAPI/).

upgrade\_context API

```cpp
get_old_input(string input_name)
```

This returns a `UNiagaraPythonScriptModuleInput` (see below). If the input does not exist this will return a blank default object instead of throwing an error.

To set a new input by type:

```cpp
set_float_input(string input_name, float value);

    set_int_input(string input_name, int value);

    set_bool_input(string input_name, bool value);

    set_vec2_input(string input_name, Vector2D value);

    set_vec3_input(string input_name, Vector value);
```

<!-- truncated: 9 of 17 lines --> — see [source](versioning-modules-and-emitters-in-niagara-effects-for-unreal-engine.md)

UNiagaraPythonScriptModuleInput API

```cpp
bool is_set()
```

This returns `true` when the user sets a value.

```cpp
bool is_local_value()
```

This returns `true` when the input is set to a local value and not a linked attribute or dynamic input.

If `bool is_local_value()` returns `true`, then you can convert the input to a python value as follows:

```cpp
float as_float()

    int as_int()

    bool as_bool()

    Vector2D as_vec2()

    Vector as_vec3()
```

<!-- truncated: 9 of 17 lines --> — see [source](versioning-modules-and-emitters-in-niagara-effects-for-unreal-engine.md)
