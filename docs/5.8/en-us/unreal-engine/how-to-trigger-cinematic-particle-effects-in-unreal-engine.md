# Enable Particles

> Source: https://dev.epicgames.com/documentation/en-us/unreal-engine/how-to-trigger-cinematic-particle-effects-in-unreal-engine

> Application Version: 5.8

A beginner's look at how to enable different types of particles in Sequencer.

This page provides a beginner's overview of triggering effects in Sequencer and is intended for those who are new to Cinematics and Unreal Engine.

#### Prerequisites

- You have read through the [Sequencer Basics](how-to-make-movies-in-unreal-engine.md) page and have created and opened a **Level Sequence** in your level.
- Your project contains [Niagara Systems](creating-visual-effects-in-niagara-for-unreal-engine.md). The example below uses effects from the [Stack O Bot project](https://www.fab.com/listings/b4dfff49-0e7d-4c4b-a6c5-8a0315831c9c).

## Adding an Effect to Sequencer

Start by adding an effect to your Level. Do this by opening the [Content Browser](understanding-the-basics/content-browser), locate a **Niagara System** asset, and drag it into your Level.

![add particle to level](https://dev.epicgames.com/community/api/documentation/image/15893179-0dfb-4039-94a7-ba087ead940e)

> [!NOTE]
> You may want to disable the **Auto Activate** property in the Particle's **Details Panel**, to prevent interference with how you want to control it in Sequencer.
>
> ![disable auto activate](https://dev.epicgames.com/community/api/documentation/image/7e9c3299-a540-478d-afd0-729b3f8a5058)

Next, with your sequence open and the Niagara System selected, click **Add Track (+)** and select **Actor to Sequencer > Add 'Niagara System'**. This adds a track referencing the effect into your sequence.

![add particle to sequencer](https://dev.epicgames.com/community/api/documentation/image/3dd64fb5-4c87-40a6-a5d6-36c54172c2e8)

Once the track is added, do the following:

1. On the Niagara track, click **Add Track (+)** and select **NiagaraComponent0**.
2. On the NiagaraComponent0 track, click **Add Track (+)** and select **FX System Toggle Track**.

![add component and add FX System track](https://dev.epicgames.com/community/api/documentation/image/15f506f5-3ae6-47e5-be63-2ea0c378c673)

## Activating the Effect

Now that your effect is added to Sequencer, there are two main ways to trigger it depending on if the effect is meant to be [continuous](how-to-trigger-cinematic-particle-effects-in-unreal-engine.md#continuous-effects) or singularly [triggered](how-to-trigger-cinematic-particle-effects-in-unreal-engine.md#trigger-effect).

### Continuous Effects

For effects that loop indefinitely, you need to create **Activate** and **Deactivate** keyframes.

First, select the FX System track, ensure the dropdown menu is set to **Activate**, then press **Enter**. This sets an **Activate** keyframe on the particle system track which enables the effect at this time.

![create activate keyframe](https://dev.epicgames.com/community/api/documentation/image/030d8ad9-590b-4595-8855-acb8cb531109)

Next, move the playhead to a later point in the sequence by dragging it. Then click the dropdown menu on the FX System track and select **Deactivate**. This sets a **Deactivate** keyframe, which disables the effect at this time.

![create deactivate keyframe](https://dev.epicgames.com/community/api/documentation/image/da5a15e1-c1de-40ed-9ce6-931f01ecfabe)

Now when you play your sequence, you should see the particle activate and deactivate at their corresponding keyframes.

![play effect](https://dev.epicgames.com/community/api/documentation/image/248f2ba7-068c-4da6-8c68-82a110eaf3c3)

### Trigger Effect

For effects that are meant to only play once, and not loop indefinitely, you can use the **Trigger** keyframe.

To start, click the dropdown menu on the FX System track and select **Trigger**. This changes the type of keyframe to Trigger, which has no enable/disable states.

![set trigger mode](https://dev.epicgames.com/community/api/documentation/image/728923e6-abdd-4516-8f89-f4045e239a90)

Next, select the **FX System** track and press **Enter** to place a keyframe. You should now see your effect play.

![create trigger keyframe](https://dev.epicgames.com/community/api/documentation/image/15b77502-eb41-4925-b291-a0dd3cb7719d)

You can set as many **Trigger** keyframes as you want for the particle system. They will all trigger with their corresponding keyframes when the sequence is played.

![multiple trigger keyframes](https://dev.epicgames.com/community/api/documentation/image/6770fab1-fa94-429e-80be-55da80ad4255)

## Animating Parameters

If your Niagara System contains [User Exposed Parameters](creating-visual-effects/getting-started-in-niagara/niagara-overview#ParametersandParameterTypes), you can animate them in Sequencer as well.

To access a parameter, click **Add Track (+)** on NiagaraComponent0 and select the **Parameter Track**. This adds a compatible [Property Track](cinematic-transform-and-property-tracks-in-unreal-engine.md) for the parameter.

![add niagara parameter track](https://dev.epicgames.com/community/api/documentation/image/bf7e9382-d48e-4590-a459-5d88fa138f20)

Next, select the Parameter Track and press enter to create a keyframe, then move the playhead to a different location and change the property value on the track to set a new keyframe for that value. You can now play the sequence to see the parameter animate.

[Video: V_Lq4m9L](https://dev.epicgames.com/community/api/cms/videos/V_Lq4m9L/embed.html)
