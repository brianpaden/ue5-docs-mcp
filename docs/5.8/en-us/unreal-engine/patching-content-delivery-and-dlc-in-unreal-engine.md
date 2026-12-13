# Patching and DLC

> Source: https://dev.epicgames.com/documentation/en-us/unreal-engine/patching-content-delivery-and-dlc-in-unreal-engine

> Application Version: 5.8

Information about packaging content for patching and delivering DLC

**Unreal Engine** can divide content into **.pak** files and deliver them to users separately from the main executable. This functionality supports DLC and patching for live services.

## General Information

The following pages contain information about the UE cooking and chunking process, how to prepare .pak files for distribution, and reference information for mounting chunks.

- [Preparing Assets for Chunking](preparing-assets-for-chunking-in-unreal-engine.md) — How to divide assets into chunks and cook them into packaging files

- [Patching Overview](updating-unreal-engine-projects-with-patches-after-release.md) — Creating updated content packages for updating your project after release.

- [How To Create a Patch (Platform-Agnostic)](how-to-create-a-patch-in-unreal-engine.md) — This page describes how to create a patch for an existing project.

## Chunk Downloader Plugin

The **ChunkDownloader** plugin is a general patching solution intended for games that need to deliver a large number of small files.

- [Setting Up the ChunkDownloader Plugin](setting-up-the-chunkdownloader-plugin-in-unreal-engine.md) — How to set up a Project Settings and Plugins for working with ChunkDownloader

- [Hosting a Manifest and Assets for ChunkDownloader](hosting-a-manifest-and-assets-for-chunkdownloader-in-unreal-engine.md) — Setting up a local host web site

- [Implementing ChunkDownloader Ingame](implementing-chunkdownloader-in-your-gameplay-in-unreal-engine.md) — How to integrate ChunkDownloader into your project, using Visual Studio and Blueprints, and how to test out the system on your local machine.

## Google Play Asset Delivery (GooglePAD)

The **GooglePAD** plugin uses Google's **Play Asset Delivery** system on the Google Play store. This patching solution is a companion to the **Android App Bundle** system, which delivers customized APKs that are optimized for users' individual devices.

You can read more about GooglePAD in the [Google Play Asset Delivery Reference](using-google-play-asset-delivery-in-unreal-engine.md).
