# Saving and Loading a Session

> Source: https://dev.epicgames.com/documentation/en-us/unreal-engine/saving-and-loading-a-session-in-unreal-engine

> Application Version: 5.8

Describes how to save (and then later reload) a session, including Annotations, Measurements, and transparency

The host and other participants in a collaborative view can save annotations, measurements, **Xray** transparency state, **3D Cut** sections, and the position of items moved by **Transform**.

## Saving a Session

To save your session, select the **Save** button, type a name for the session, then press Enter.

![Image](https://d1iv7db44yhgxn.cloudfront.net/documentation/images/a8b1576b-5af5-4251-995f-941406de835e/01-save-button_ue5.png)

Click for full image.

Each participant saves their session in their own local copy of the collaborative view package.
Sessions are saved in the `YourProjectName/Saved/SaveGames` sub-folder.

> [!NOTE]
>
> The current positions and rotations of you and other participants are not saved.
>
> You cannot modify a saved session or use the name of an existing saved session.
>
> You cannot save and restore sessions while in VR mode.

## Loading a Session

To load a saved session, select the menu next to the **Save** button, then select a session.

![Image](https://d1iv7db44yhgxn.cloudfront.net/documentation/images/2aa5e20b-b81f-4198-86a6-145ed7424737/02-load-session_ue5.png)

Click for full image.

The list of sessions includes those you have saved, as well as those saved by any other participants who are currently connected.

## Load States in the Unreal Editor

You can now reload saved states directly in the editor:

1. Copy the **.sav files** representing the states you want to reload as well as the **MainSaveGame.sav** file from your Saved / SaveGames folder from your application into the same folder in your project.
2. In the editor, open the **CollaborativeViewer > Blueprints > Tools** folder, select the **Editor\_CollabViewerUtility\_BP**. Right-click and select **Run Editor Utility Widget**.
3. A widget containing the Default state selector will appear, you can now select one of the copied states from the drop down list.
4. You might need to move the camera in the viewport to refresh the parameters.

![Save states in the editor](https://d1iv7db44yhgxn.cloudfront.net/documentation/images/38a1ac2d-4b12-4abb-9375-482ef985044b/03-load-states_ue5.png)

Click for full image.
