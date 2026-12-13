# Collab Viewer Templates

> Source: https://dev.epicgames.com/documentation/en-us/unreal-engine/collab-viewer-templates-in-unreal-engine

> Application Version: 5.8

Describes how to get started doing collaborative VR and desktop design reviews with the Collab Viewer Templates.

The Collab Viewer Templates join multiple people together in a shared experience of the same 3D content. They are intended to make it easier and quicker for your team to review and communicate about designs in realtime, so that you can identify problems and iterate on the content more efficiently.

## Industry-Specific Templates

Unreal Engine offers two Collab Viewer Templates to work with, that are customized for specific user needs.

* OEM/Manufacturing: This template has custom content intended for automotive design. It includes different types of lights present in the scene to demonstrate effects on car surfaces under different conditions.

  ![OEM manufacturing template](https://d1iv7db44yhgxn.cloudfront.net/documentation/images/48d55d8a-7511-4026-bc2f-ecd45b34854d/oem-manufacturing-template.png)

  Click image to expand.
* AEC: This template has custom content intended for architecture, engineering, and construction, including a sample building to demonstrate how to set up an architectural mockup.

  ![AEC template](https://d1iv7db44yhgxn.cloudfront.net/documentation/images/47ff2a25-2718-447a-9db7-99eb0d624aa1/aec-template.png)

  Click image to expand.

Every participant in a Collab Viewer session can use a computer set up with a standard mouse and keyboard, or with a VR headset and motion controllers. The Templates offer a variety of built-in tools for interacting with the scene content at runtime. Every participant can move objects around, change objects to a see-through X-Ray material, play animations that "explode" content into different spatial arrangements, and more. Everyone sees an avatar of each other person in the session, and can use a laser pointer tool to point out features of the environment:

![Review with multiple simulataneous users](https://d1iv7db44yhgxn.cloudfront.net/documentation/images/ee5139d8-d331-4cff-8de0-41046ac5e736/collabviewer-overview.png)

Click image to expand.

The Collab Viewer Templates handle most of the difficult problems inherent in multi-viewer experiences, including setting up connections and replicating presence information between multiple computers. Use one as a starting point for your design review experiences, so that you can spend less time setting up networking and more time thinking about your designs. And, while they are most useful for evaluating and communicating your designs in a team environment, they offer enough interaction and navigation controls to be a good a starting point even for single-person experiences around your 3D content.

All of the interaction and navigation controls are provided by Blueprint classes in the Project, so you can customize them, learn from them, or even copy them into your own Projects. For more about working with Blueprint, see [Blueprint Visual Scripting](blueprints-visual-scripting-in-unreal-engine.md).

The pages in this section describe everything you need to know to get started with the Collab Viewer Templates, and to use them for your own content.

> [!TIP]
>
> For a video walkthrough of the Collab Viewer Templates that demonstrates many of the concepts and procedures described in this documentation, see the recorded webinar:
>
> [Video: https://www.youtube.com/watch?v=5hZvKNv8wZo](https://www.youtube.com/watch?v=5hZvKNv8wZo)

## Workflow

The typical usage pattern for a Collab Viewer Template is:

1. Create a new Project from the Template, or bring the Template content into your own existing Project.
2. Set up the Project with the content you want to share with others.
   This typically involves the same kinds of data import and look development tasks that you would do in any Unreal Engine Project. For details on specific considerations that you'll need to keep in mind when setting up your content, such as collisions and navigation meshes, see [Adding Your Own Content to the Collab Viewer](adding-your-own-content-to-the-collab-viewer-in-unreal-engine.md).
3. Use the tools built in to the Unreal Editor to package your Project to an executable file.
4. Share that file with the people who need to be part of the collaborative review.
5. One person launches the packaged Unreal Engine application and starts it up in server mode.
6. Each other person who wants to be part of the same viewing session launches their copy of the application on a separate computer and joins the server session.

For a detailed tutorial that walks you through the steps above using the default content in the Template, see the [Quick Start](collab-viewer-template-quick-start-in-unreal-engine.md).

## VR Support

The Collab Viewer Templates use the OpenXR plugin by default to support VR headset interactions. The custom plugins for individual platforms such as Oculus VR and Steam VR are still supported and can be re-enabled if necessary.

## Getting Started

- [Collab Viewer Template Quick Start](collab-viewer-template-quick-start-in-unreal-engine.md) — A complete, step-by-step guide to getting up and running with the Collab Viewer Template.

## How-To Guides

- [Annotating in the Collab Viewer](annotating-in-the-collab-viewer-in-unreal-engine.md) — Describes how to take quick notes at runtime in the Collab Viewer Template.

- [Measuring in the Collab Viewer](measuring-in-the-collab-viewer-in-unreal-engine.md) — Describes how to add measurements at runtime in the Collab Viewer Template.

- [Saving and Loading a Session](saving-and-loading-a-session-in-unreal-engine.md) — Describes how to save (and then later reload) a session, including Annotations, Measurements, and transparency

- [Adding Your Own Content to the Collab Viewer](adding-your-own-content-to-the-collab-viewer-in-unreal-engine.md) — Describes how to get your own models into the Collab Viewer Template.

- [Working with Bookmarks in the Collab Viewer Template](working-with-bookmark-in-the-collab-viewer-template-in-unreal-engine.md) — Describes how to place Bookmarks in your Level to provide pre-set points of view, and how to assign those Bookmarks to hotkeys.

- [Setting Up Explode Animations](setting-up-xr-explode-animations-in-unreal-engine.md) — Describes how to set up an

## Reference

- [Interacting with the Collab Viewer](interacting-with-the-collab-viewer-in-unreal-engine.md) — Describes how to control the camera and interact with content at runtime in the Collab Viewer Templates.

- [Networking Requirements for the Collab Viewer](networking-requirements-for-the-collab-viewer-in-unreal-engine.md) — Describes requirements and considerations that apply when you connect multiple computers together into a design review experience.
