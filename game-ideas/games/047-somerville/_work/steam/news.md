# Announcements and patch notes, app 1671410
Source: https://store.steampowered.com/news/app/1671410/ , read 2026-12-25. 12 posts, newest first.

## List
- 2023-12-21  The Original Somerville Soundtrack - Out now on Steam!
- 2023-11-15  One Year of Somerville! 🎉
- 2023-11-03  Somerville - The first two audio tracks are OUT!
- 2023-08-31  Somerville - Patch 4 & PlayStation News
- 2023-07-09  Building Sediment Part 2: Visuals
- 2023-06-30  Building Sediment Part 1: Gameplay Systems
- 2023-04-12  Patch 3
- 2023-02-24  The English Countryside: A Case Study on Somerville's Art Side
- 2022-12-16  Patch 2
- 2022-12-01  Patch 1
- 2022-11-17  STEAM HOTFIX 1 UPDATE ANNOUNCEMENT
- 2022-11-15  Somerville is out now!

## Texts (long ones shortened)

### 2023-12-21  The Original Somerville Soundtrack - Out now on Steam!
Earlier this year, we've released the Somerville Soundtrack on all major music streaming platforms to celebrate the game's anniversary. Today we're excited to share that the Somerville Soundtrack is now also available on Steam !

https://store.steampowered.com/app/2698480/Somerville_Original_Soundtrack/

The Original Somerville soundtrack features 14 songs by the talented Matteo Cerquone and Dominique Charpentier, that you will have heard throughout your journey into the game.

~ Jumpship

https://store.steampowered.com/app/1671410/Somerville/

### 2023-11-15  One Year of Somerville! 🎉
Time flies when you're on an adventure, and today we raise our glasses to celebrate the one year mark of Somerville! It's been an incredible journey full of the haunting echoes of an alien invasion.

As a thank you for your support, Somerville is now a whopping 50% off on Steam until the 20th of November. It's the perfect time to join or revisit this captivating narrative-driven sci-fi adventure.

Furthermore, the soundtrack of Somerville, featuring 14 songs by the talented Matteo Cerquone and Dominique Charpentier, will hit all major music streaming platforms on the 17th of November, allowing you to listen to the melodies wherever you go.

Thank you for playing and please join us in celebrating the first anniversary of Somerville.

~ Jumpship

https://store.steampowered.com/app/1671410/Somerville/

### 2023-11-03  Somerville - The first two audio tracks are OUT!
Hey friends,

The first two Somerville tracks are available on Spotify!

Understanding (feat. Dominique Charpentier) Listen on Spotify

Intro (feat. Dominique Charpentier). Listen on Spotify

### 2023-08-31  Somerville - Patch 4 & PlayStation News
Hey friends,

Thank you for the continued support of Somerville and all of your recent reviews. We've been working hard over the last few months on fixing a few bugs and adding additional language support so that more of you around the world can experience Somerville in your native language.

We're very happy to now support a total of 24 different languages in our game! This update adds support for 11 additional languages!
- Arabic
- Turkish
- Russian
- Hungarian
- Czech
- Danish
- Dutch
- Finnish
- Norwegian
- Swedish
- Ukrainian

We also recognised that a lot of you were experiencing problems playing Somerville on foreign keyboards. We worked with a few very helpful people in the community to identify what was happening and have included a change in this patch that will allow all keyboards to work with our game.

Bug Fixes & Changes
- Fixed various audio issues
- Fixed and improved a number of issues with controller vibration
- Various foreign keyboard support changes & improvements
- Support for 11 additional languages (Thanks again for all of the love and support!All the best and stay healthy!)

In other news... Somerville is on Playstation 4 & 5

We are extremely happy to be releasing Somerville on PlayStation 4 & 5. It's got the same features and support the current Steam version has, and for those wondering, we've done a bit of work to make the Dual Sense controllers feel right on Playstation 5 too!

The Somerville Team

https://store.steampowered.com/app/1671410/Somerville/

### 2023-07-09  Building Sediment Part 2: Visuals
We're back with part 2 of our technical breakdown of sediment, this time focusing on the visuals, you can find part 1 here: Building Sediment Part 1: Gameplay Systems

The look of sediment evolved radically over the course of development, while we had a wealth of concept art showing it in different forms, from creatures to ships, and many references giving inspiration for its different states, we didn't have exact key art we needed to recreate. Part of this was due to not knowing what was even possible for such a dynamic material in a real-time game environment, and part was intentional, to allow any interesting ideas from experimenting with rendering techniques to bring about something new and exciting.

Ultimately we wanted sediment to have a fractured surface, that when broken down, revealed a detailed structure of aligned rods, the patterns and structures echoing long forgotten architecture from the Monolith’s early planet based civilisation.

Our experiments ranged from instancing geometry over surfaces, generating meshes and applying subdivision effects at runtime, real-time constructive solid geometry, ray marching, and finally the instancing approach shown here.

There are many layers to the effect, but the core geometry is created by instancing pre-fractured meshes inside the fill area, then scaling and warping their fracture pieces to conform to the shape and add surface detail.

Following are the steps we take to render…

Copy voxel fill data from the CPU array to a 3D texture

Extrapolate border voxels to improve accuracy of the next step

Create a signed distance field (SDF) representing the fill boundary

Instance meshes in filled areas, using pre-fractured meshes near the fill boundary

Hide pieces that are in empty areas, and warp them conform to the SDF

Rotate pieces to create a fractured surface, and adjust colour near the melted area

Generating an SDF

Debug view of a partially melted sediment chunk, showing the signed distance field contours

From the voxel data, we get an implicit surface where fill values of 1 are inside, 0 are outside, and 0.5 can be considered on the boundary. We tried generating geometry that matched this surface, however the blocky nature of the data created a lot of artefacts as a chunk melted and the boundary moved, particularly noticeable when we had a low-resolution voxel grid combined with more detailed geometry. This was quite a common scenario as we wanted to keep the two decoupled, so we could balance CPU and GPU resources, and adjust the visuals without breaking carefully tuned gameplay.

Signed distance fields (SDFs) are anything that tell you how far a given position is from the surface of some geometry, positive if you are outside the geometry, negative if you are inside. By processing our fill values and turning them into an accurate SDF, we were able to smooth out discontinuities in the data, and unlock a lot of useful techniques.

For runtime speed, we initially tried using the MIPs of the voxel fill 3D texture as an approximate SDF, but picking a high LOD means you lose detail close to the boundary, and a low LOD doesn’t tell you anything far from the boundary. There is probably a solution based on blending LODs, but we didn’t pursue this.

We considered the popular jump flood algorithm (JFA), which can extract an accurate SDF after a few iterations, but it’s not very practical for our use case. We’re working with 3D textures, so we’d need a 3-channel texture; we want inside a

### 2023-06-30  Building Sediment Part 1: Gameplay Systems
Hello again,

Following our case study on Somerville 's art, we now have a technical breakdown of sediment by our programmer Jay Steen and graphics programmer Thomas Hooper. It's a long and detailed update, so we are publishing it in two parts. The following is part 1, and part 2 is here Building Sediment Part 2: Visuals ; we hope you enjoy it!

First a quick demonstration; in the game, Earth is invaded by an alien entity known as the Monolith, who embody a strange malleable material we call sediment, deposits of which are left scattered in the environment. Our protagonist gains the ability to control these sediment deposits:
- Melting: by combining your blue power with a light source, you can melt a deposit
- Regrowing: some will regrow back into their original shape
- Solidifying: using your red power, you can create a burst that freezes this regrowth

There are many of these sediment deposits throughout the game, for which we built tools to design and sculpt:
- Simple bounding boxes are placed
- These are sculpted using sphere and box shapes (constructive solid geometry)
- Detail is added to the surface by fracturing the chunks, using the same sculpting tools

Development process

Before diving into the details of how this all works, a few notes on the development process.

There were a lot of expectations for sediment, we knew it was going to be a core part of the gameplay and world, but weren’t entirely sure how we wanted it to work or look, so we started with basic functionality and visuals, tried them in-game, and evolved them to fit whatever new requirements fell out. Following are a few parts of the process that worked well:

Building it twice

Initially we wanted two distinct forms of environmental sediment, dead and discarded sediment chunks, and an alive ground-covering sediment web. We built the sediment web first, which shared a lot of functionality with sediment chunks, but was much simpler by virtue of being height-map based, instead of fully volumetric 3D. This version didn't get used in the final game, but gave us a great foundation to work from for chunks, it's always easier to build something the second time!

Parallel development

There were two distinct streams to development, the gameplay systems, and the visuals. These progressed at different rates so we needed to be careful to not break one when updating the other, but also needed the freedom to radically change each part as needs arose. Thankfully, after building the sediment web, we knew that we'd take a voxel based approach for the gameplay systems, and that storing this data in a 3D texture would work well for the rendering technique we had planned. This voxel data structure, and the code that managed it, acted as a contract between the separate systems and was built collaboratively. This, combined with code review and regular testing, meant we rarely introduced new bugs in each system.

How it works
- Artists place volumes of sediment in the level, and sculpt them with box and sphere primitives, we call these volumes 'chunks'.
- The core structure is a 3D grid of nodes containing a fill value; when the player shines light on the chunk, nodes near the surface have their fill amount reduced, exposing more nodes behind.
- A signed distance field (SDF) representing the boundary to the filled area is calculated, and used for rendering.
- To render, the volume is filled with a grid of instanced meshes, which are then deformed to match the SDF.
Gameplay implementa

### 2023-04-12  Patch 3
Hey friends,

Thank you for all of the recent reviews and your continued support of Somerville, it means a lot.

We acknowledge that the “no rope” bug that some of you have experienced early on in the Forest level is really annoying and has prevented you from progressing to the end of the game. We’ve been working on finding the cause and we’re pleased to finally release this patch with a fix for it.

We’d like to thank the community for getting in touch and assisting us with more info and testing various theories while we figured it out.

We hope that those who experienced this bug will come back and give Somerville another go.
Bugs:
- Fixes missing rope issue in the well puzzle early on in the game

Thanks again for all of the love and support!

All the best and stay healthy!
The Somerville Team

### 2023-02-24  The English Countryside: A Case Study on Somerville's Art Side
Hey friends,

Since the release of Somerville, the dust has finally cleared a bit, and we'd like to take this opportunity to tell you more about the background and inspirations with some updates here on Steam. Let's start with the arts and the looks of Somerville.

One of the main goals for the Art team on Somerville was to capture the unique mood and textures of the English Countryside and together with the Design team translate those to a fitting stage for the story we wanted to have the players experience. We set out to achieve this, not so much through it’s most striking and well known features, but through staying true in the depiction of its more subtle qualities, characteristics and elements. To make it not so much recognisable and identifiable at a glance, but felt and experienced in its very particular way.

Below are some sample snapshots of the concept and visual direction process, that we hope will give an idea of where and how a lot of the final in-game visuals, the art team built, originated. This is by no means a complete process log and omits an enormous amount of exploration work or key pieces of concept art and world/story maps that might prove major spoilers to the experience.

Flight over Muddy Fields, a piece of concept art done in the run-up to one of our trailers, that helped solidify the final look, texture and patterns of the fields.

Inspiration & Reference

Lived Experience

Before becoming a mostly remote studio, Jumpship had its start in Guildford amidst the Surrey Hills. It was a natural choice to use that personal experience of the landscape and small town aesthetic elements to serve as a basis for creating a more immersive setting and experience. One that feels close and personal. Together with Guildford and its steeply climbing highstreet, architectural elements and pieces of layout from a few other nearby, small towns were used. Marlow’s bridge, highstreet and cathedral and Godalming’s distinct church spires served as sources.

Artistic Influence & Inspiration

Early on and at several, progressively deepening, stages throughout the process of development we looked at a wide range of references and sources of inspiration, from life experience, photography and art - past and contemporary, but a few names we kept going back to: George Shaw, Jack Simckock and Maurice Wade. Artists that have perfectly captured the spirit and image of urban, rural and natural England in the present and not so distant past. Masters of minimal realism and graphic composition, often close to classic travel poster art, of subtle natural light and shade, of the understated, yet rich colour palette(Georgi Shaw), of textures abstracted to perfection to not over-explaining, but suggest just enough to create the perfect impression of materiality.

Concept Art & Visual Direction

Early Mood & Setting exploration

Invasion over the English Countryside by Ian McQue

Very early in the process of development on Somerville, alongside extensive world building and mapping of the story progression through the world, a series of concept illustrations and sketches were created by Ian McQue. Those mood pieces helped establish a high baseline for the stylistic direction and the right mix of visual elements, to create the perfect balance of stylisation and authentic realism for our English Countryside setting.

Story Maps, Beats & Speculative Location Thumbnails

The Forest was one of the first we extensively worked on and explored, as one of our e

### 2022-12-16  Patch 2
Thanks for all the online review comments and further bug reports. We’ve been working to improve the player experience in time for the upcoming holidays. Your continued love and support means a lot to us and we’re pleased to release Patch 02 with the following fixes, improvements and a new feature:

Bugs:
Fixes various player character getting stuck and falling out of the world bugs
Fixes worse offending character animation pops and glitches
Fixes some localisation string bugs
Fixes many other smaller visual bugs and flaws

Improvements:
Tweaks to radius and angle parameters to improve various interaction reliability
Improved environment collision throughout the game to fix and improve snagging and unnatural movement
Adjusting lighting across the game to improve readability of the player path and interactions
Improved visual consistency of interactable objects and removed/subdued non-interactable ones that looked misleading across the game to improve interaction readability
Continued performance improvements

New Feature:
Petting the dog at key moments when the dog is standing or sat still

We’re ensuring the team gets some well deserved rest over the coming holidays. We'll be back in the New Year to continue our support of Somerville.

### 2022-12-01  Patch 1
Thanks for all the bug reports and love that you’ve been sending our way, it’s much appreciated. We’ve been hard at work since the launch of Somerville fixing as many issues as we can, and we’re pleased to release Patch 01 with the following technical and performance improvements:

Performance:
Adds additional options to allow finer control of optimisations
Improves performance on both high and low end systems
Fixes bug preventing low quality graphics setting from working
Fixes most stalls that were occurring on low end systems

Other:
Adds full screen option
Fixes various vibration controller issues
Fixes various conditional gameplay blockers
Various quality of life and play-experience improvements

We’re moving onto Patch 02 next.

### 2022-11-17  STEAM HOTFIX 1 UPDATE ANNOUNCEMENT
Thank you for playing Somerville, we’ve been blown away by all the love you’ve sent our way since release!

This hotfix addresses most of the keyboard issues that have been reported, plus a couple of critical bugs.

We’re working on additional patches to address more of the reported issues. Your patience is appreciated.

### 2022-11-15  Somerville is out now!
FAMILY
You embark on a journey to find the whereabouts of your family in the wake of an alien invasion.

THE INVASION
Live through the personal struggles of a young family separated in the final moments of a global conflict against a hostile alien civilisation. Discover first hand the full impact on others of this catastrophic event.

EXPLORE , LEARN , COMMUNICATE
Explore the devastation left behind by the invading alien force and those who resisted, learning more about their motives and methods the further you journey.

KEY FEATURES
- Solve the puzzles of an altered landscape drenched in alien sediment
- Flee, hide from or negotiate dangerous encounters
- Observe and learn form every alien entity
- Dig deep and find your way to multiple endings, their meaning and significance
