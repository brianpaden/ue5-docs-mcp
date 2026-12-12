# Live Link Hub Quick Start

> Source: https://dev.epicgames.com/documentation/en-us/unreal-engine/live-link-hub-quick-start-in-unreal-engine

> Application Version: 5.8

This page provides the basic steps to set up and get started using Live Link Hub.

## Activate Required Plugins in Unreal Editor

To enable the Live Link Hub plugin navigate to **Edit** > **Plugins** and open the **Plugin Browser**. Search for "Live Link".

![Live Link plugins](https://dev.epicgames.com/community/api/documentation/image/c7275950-d773-48b3-9181-822cf381a75c)

Enable the Live Link Hub plugin entry.

```json
{
  "type": "callout",
  "callout_type": "note",
  "blocks": [
    {
      "type": "paragraph",
      "content": "Live Link - this plugin is on by default in blank projects. You may have disabled it previously. If so, enable it now.",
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

Restart the editor.

## Launch Live Link Hub

On the menu there will be a new entry for Live Link Hub. Navigate to **Tools->Live Link Hub**.

![Live Link Hub in the Tools menu](https://dev.epicgames.com/community/api/documentation/image/d6af2b64-0d1d-42c3-9fb6-ccd66329ead8)

This will launch Live Link Hub on your machine.

If you want to run Live Link Hub on a machine that does not have Unreal Engine installed, you can download Live Link Hub from the [Epic Games store](https://store.epicgames.com).

When starting Live Link Hub, any client PCs on the same network, running Unreal Editor with the Live Link Hub Plugin enabled, will be listed in the Clients panel.

Your editor session should already be listed on the right-most Clients panel.

![An Unreal Editor session in Live Link Hub](https://dev.epicgames.com/community/api/documentation/image/f29e5921-e70e-4712-8097-3c977abba1cf)

In UE, the message bar will show a green Live Link Connected banner:

![Live Link Connected banner](https://dev.epicgames.com/community/api/documentation/image/e28c6c8d-d4f1-4c38-9c1c-35b79d8b4077)

If there is an error, the message bar will show a warning message:

![Live Link Hub Error warning message](https://dev.epicgames.com/community/api/documentation/image/b76cf9c6-9814-4ae9-bc7b-3165a631f8ec)

Open the Live Link panel in UE to check if there is a source listed, labeled Live Link Hub. It should appear as follows:

![Live Link Hub source in the Live Link panel](https://dev.epicgames.com/community/api/documentation/image/de29f6ed-50c1-4ec2-91df-1081469311c2)

If there is no Live Link Hub source listed, you can add it manually by clicking **+Add Source**.

New clients (engine sessions) are automatically added to Live Link Hub when they are brought online. They will be listed as disconnected when they are no longer connected.

## Add a Source

To add a source of real time animation data, click **+Add Source** on the **Sources** panel:

![Add a source](https://dev.epicgames.com/community/api/documentation/image/cd4a0e3b-6c45-465b-b442-f4620f84b9f4)

Data will be sent to all the connected clients. Your source’s subjects will be listed on the central **Subjects** panel:

![Your source's subjects](https://dev.epicgames.com/community/api/documentation/image/8e8632eb-bba7-4d79-ad95-e56e67d3bb1d)

And in UE, if you click the Live Link Hub section of the message bar or open the Live Link Panel you will see the subjects listed:

![Live Link subjects listed in Unreal Engine](https://dev.epicgames.com/community/api/documentation/image/7b5ff639-a16c-4765-95f3-514ea47d4c38)

Data is now streaming to your Unreal Editor(s), to be consumed as described in the [Live Link documentation](https://dev.epicgames.com/documentation/unreal-engine/using-live-link-data-in-unreal-engine?application_version=5.8).

## Advanced Topics

### Launching from the Command Line

You can launch Live Link Hub from the command line, which provides access to some additional launch arguments.

If you are running Live Link Hub from an Unreal Engine install, you can optionally enable the following Live Link Plugins in Hub:

- LiveLinkFreeD
- LiveLinkPrestonMDR
- LiveLinkMasterLockit
- LiveLinkVRPN

Press Windows+R and type CMD. Press enter to open a command line window.

Type and execute the following command:

```json
{
  "type": "code_snippet",
  "description": "",
  "snippet_type": "cpp_programming",
  "title": "",
  "code_preview": "[your install directory]\\Engine\\Binaries\\LiveLinkHub.exe -EnablePlugins=&quot;LiveLinkFreeD,LiveLinkPrestonMDR,LiveLinkMasterLockit,LiveLinkVRPN&quot;",
  "lines_of_code": 1,
  "id": 51819,
  "url_signature": "eyJzbmlwcGV0X2lkIjo1MTgxOSwidXJsX2V4cGlyZXNfYXQiOiIyMDI2LTEyLTA2VDAyOjM4OjUxKzAwOjAwIn0=--f2a7ae8f971fe7581d11e105a4a5b1fb65c31f5f1a523083043b5ce95c5a2d38",
  "settings": {
    "is_hidden": false
  }
}
```
