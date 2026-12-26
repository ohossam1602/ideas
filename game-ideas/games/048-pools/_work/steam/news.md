# Announcements and patch notes, app 2663530
Source: https://store.steampowered.com/news/app/2663530/ , read 2026-12-25. 37 posts, newest first.

## List
- 2025-12-19  Update notes (19th December 2025)
- 2025-06-06   POOLS joins the World Ocean Day Charity Steam Sale
- 2025-06-05  VR mode available in Demo version
- 2025-06-03  Update notes (4th June 2025)
- 2025-05-30  PC VR is here
- 2025-04-26  Hotfix (26th Apr 2025)
- 2025-04-25  Update notes (25th Apr 2025)
- 2025-04-21  Chapter 0 is Here – A Free New Level
- 2025-03-25  Chapter 0 Beta update
- 2025-03-21  Release dates for Chapter 0 and PC VR locked in!
- 2025-02-03  POOLS Chapter 0 Beta test is now LIVE!
- 2024-12-16  Update notes (16th Dec 2024) - Fixes, settings and holidays
- 2024-12-05  VR Beta update - all chapters now available for owners of the game
- 2024-11-27  Vote for POOLS in the Steam Awards
- 2024-11-15  Update notes (14th Nov 2024) - Fixes, tweaks and Steam Community Items
- 2024-10-25  PC VR Beta testing has begun
- 2024-10-23  Update notes (23rd Oct 2024) - Going underwater
- 2024-09-12  POOLS is coming to PC VR
- 2024-07-22  Jump in and grab a deal. POOLS is now 20% off!
- 2024-06-14  Update notes (14th Jun 2024) - the Steam Deck update
- 2024-05-31  The POOLS Soundtrack is now available to buy
- 2024-05-21  Update notes (21st May 2024)
- 2024-05-04  Thank you
- 2024-04-29  Update notes (29th Apr 2024)
- 2024-04-28  Update notes (28th Apr 2024)
- 2024-04-27  Update notes (27th Apr 2024)
- 2024-04-26  Hotfix for Steam language selection
- 2024-04-26  Update notes (26th Apr 2024)
- 2024-04-26   POOLS is now available to play!
- 2024-04-26  POOLS Release Stream of Chapter 1 & 2!
- 2024-04-22  POOLS event at Beijing, China
- 2024-03-30  Update: Puddles, settings, tweaks and fixes
- 2024-03-26  Release date: 26th April
- 2024-02-23  Update: Fixes and tweaks
- 2024-02-16  Update: Chairs and Settings
- 2024-01-23  Update: Devlog2
- 2023-12-16  Update: Fixes, tweaks and ladders

## Texts (long ones shortened)

### 2025-12-19  Update notes (19th December 2025)
Hello, PC & PCVR players, you haven’t been forgotten! The VR experience has gotten a complete graphics overhaul. The new version of VR mode on PC is now much more performant so if you’ve had any issues running it before, now is a good time to give it a new try.

On flatscreen mode we decided to roll back to using Unity’s own SSGI instead of the previously implemented GI solution. This leads to the lighting looking a bit different in some areas. The decision was made because of unsolved compatibility issues on some systems and to make the project easier to maintain.

If any of you prefer the look or feel of the earlier version of POOLS either in flatscreen or VR, we will leave it up to be downloaded from Steam (instructions at the end of this message). Personally we prefer the look and performance of the latest update though!

Along with this update we want to wish happy holidays and new year to all of you who celebrate! Thank you so much for supporting us!

Full changelog:
- VR: Complete performance overhaul with URP rendering pipeline [/*]
- Updated lighting to Unity’s SSGI instead of HTrace WSGI [/*]
- Updated Unity engine version (Fixes CVE-2025-59489 Unity Runtime Vulnerability) [/*]
- Added barefoot footstep sounds for all missing surface types [/*]
- Fixed dods diver achievement activating in a wrong spot [/*]
- Chapter 0: Fixed a bug where VR player up direction would sometimes have unintentional rotation applied on startup [/*]
- Chapter 0: Fixed a bug where player could get stuck in a room with lots of chairs and a speaker [/*]
- Chapter 0: Disabled auto save in few places in where you could get stuck by loading auto save [/*]
- Chapter 0: Fixed level restart not working properly sometimes (fixes number of the beast achievement) [/*]
- Chapter 2: Fixed several lighting artifacts on lowest lighting settings [/*]
- Chapter 3: Added invisible colliders to help prevent moving through some railing objects [/*]
- Chapter 3: Fixed pool glitching near start of ch3, if you go under the metal railing and walk the stairs down [/*]
- Chapter 4: Updated materials to some objects [/*]
- Chapter 4: Fixed invisible water at the start [/*]
- Chapter 5: Fixed footstep sounds when walking over glass windows [/*]
- Chapter 5: Fixed a bug where player would jerk upwards when stepping on the bottom part of a ladder in flatscreen mode [/*]
- Chapter 6: Updated audio for the hallway event [/*]
- Fixed audio volume setting not loaded correctly sometimes [/*]
- Fixed water dripping sounds being dependant on frame rate and not working correctly with crouch [/*]
- Fixed black lines in duck texture [/*]
- VR: Fixed a bug where snap and smooth turn rotation pivot position was not perfectly centered to the head position [/*]
- VR: Added more detailed colliders, and hand touch sounds for different materials [/*]
- VR: Fixed a bug where an invisible teleport snap anchor would be created in the game world at position (0, 0, 0) [/*]
- VR: Added water dripping effects on camera lens [/*]
- VR: Added recovery logic for if a VR hand model gets stuck within the environment [/*]
- VR: Fixed incorrect footstep sounds on glass floors (Ch2) [/*]
- VR: Fixed footsteps sounds repeatedly playing when standing still on an escalator [/*]
- VR: Fixed a bug where crouching activated water dripping sound even on dry land [/*]
- VR: Fixes to waterslides, to prevent getting stuck [/*]
How to access the previous version
- Right click the game in Steam and open the “Properties” win

### 2025-06-06   POOLS joins the World Ocean Day Charity Steam Sale
Hello everyone, We’re proud to share that POOLS is taking part in the WDC World Ocean Day Charity Steam Sale , which runs from June 5 to June 12 . This special event supports the wonderful folks at Whale and Dolphin Conservation (WDC), the leading global charity dedicated to protecting whales, dolphins, and the oceans they call home. Proceeds from the sale will help fund critical global conservation work, including missions to remove deadly ghost fishing gear from the sea, and operations where divers clear lethal entanglement hazards from reefs, the seabed, and shipwrecks in UK waters - protecting both marine life and scuba divers. By picking up POOLS (or grabbing a copy for a friend), you’re not just diving into liminal spaces, you’re helping protect the real world too. If you want to read more about WDC, you can do so here: https://whales.org/ The charity sale goes live June 5 at 10 am PDT | 7 pm CEST. Let’s save some whales and dolphins!
Tensori

### 2025-06-05  VR mode available in Demo version
PC VR mode is now available for free in the Demo version of the game (Windows only). Thank you for your patience & keep your feedback coming so we can keep improving the VR mode to be as enjoyable as possible! ːfancyduckː

### 2025-06-03  Update notes (4th June 2025)
Full changelog:
- Chapter 0: Fixed hotel doors sometimes opening to wrong directions
- Added "deletePlayerPref" command to the developer console - Example: "deletePlayerPref vr-tracking-origin-mode" command restores the VR tracking mode back to seated mode
- (VR) Improved standing / roomscale VR tracking mode - reduces the chances of camera getting stuck on the floor when enabling the setting
- (VR) Fixed bugs related to water slide entering: players could get stuck inside the environment, players wouldn't be teleported to the exit position when the "skip water slides" setting was enabled
- (VR) Added a tiny bit of smoothing to free movement to help eliminate judder
- (VR) Optimized some volumetric effects in Chapter 0
- (VR) Added "haptics intensity" slider to gameplay setting
- (VR) Disabled transparent material screen space reflections because of compatibility issue with water surface shader

We are investigating and pursuing performance optimizations with the goal of switching the rendering mode to multi-pass rendering in the future. Screen space water reflections do not have the misalignment issue when using multi-pass rendering, but it does come with a larger performance overhead when compared to the currently active single-pass instanced mode.

Thank you very much for the VR related feedback and every bit of support we've received thus far! We'll continue fixing bugs and working towards those performance improvements.

Also - VR support will be added to the Demo version hopefully tomorrow. We'll post an update about it once it is available.

### 2025-05-30  PC VR is here
PC VR mode is out now as a free update!

Full changelog
- Windows: Add PC VR support
- Add view distance setting
- Chapter 2: restored "Look At" event functionality to the statue surrounded by plastic chairs
- Chapter 2: possibly make Anatidaephobia easier to trigger
- Linux: Fix crash at the end of chapter 6 which caused ch0 to not unlock

Note: For Linux and Mac users; the VR is not officially supported, but might work. Feedback appreciated

### 2025-04-26  Hotfix (26th Apr 2025)
Full changelog:
- Chapter 0: improved audio stability and performance - should fix most audio crackling issues
- Chapter 0: fixed missing audio clip variant for "Laminate" surface type footstep

Patch is now out on Windows and Linux. Mac version will be updated as soon as we can.

### 2025-04-25  Update notes (25th Apr 2025)
Full changelog:
- Chapter 0: Prevent getting stuck on concrete thing on water
- Chapter 0: Add clock to one certain room
- Chapter 0: Fixed missing ceilings
- Chapter 0: improved audio stability and performance
- Remove small imperfections from shallow water footsteps such as metallic noise and hard wind noises
- Add subtle underwater ladder sounds
- Add more barefoot sounds
- Chapter 2: Added autosave support for Art Connoisseur achievement progress
- Applied a potential fix for Steam achievements not unlocking

### 2025-04-21  Chapter 0 is Here – A Free New Level
Hello everyone,

The waters of POOLS just got deeper. Chapter 0 - a brand-new free level, is now available!

This free content update is our way of saying “thank you” to all of you here. Over the past year, POOLS has grown beyond our wildest dreams, with over 4,000 Overwhelmingly Positive Steam reviews. Thanks to you, our small team has been able to work on POOLS as a real job. We are a fully-fledged, real studio. So thank you for making our dreams come true. Your support means everything, and Chapter 0 is our way of saying thanks.

But that’s not all. A free PC VR update is coming May 30, 2025 , letting you experience POOLS in an entirely new way. Plus, App Store and PS5 releases, along with PS VR2 support, are also planned for later this year.

So whether you're returning to the water or diving in for the first time, POOLS: Chapter 0 is waiting for you to explore.

Note: Chapter 0 is unlocked after all other chapters are completed

Have fun playing Chapter 0 and don’t get lost,

Tensori

https://store.steampowered.com/app/2663530/POOLS/

Full changelog
- Add Chapter 0
- Add new achievements
- Fix Steam achievements sometimes not working
- Lower chance of "vent creeps"-sound
- Chapter 3: player can now take a seat in sauna rooms
- Added C as alternative crouch key
- Fix crouch getting stuck when going swimming when crouching
- Fix right-to-left languages (Arabic, Hebrew) not rendering correctly
- Fix small hole in a wall in chapter 2
- Add new lighting / GI system
- Fix dropdown translations
- Update translations of several languages
- Small CPU performance optimization
- Underwater screen effect
- Fix user post processing settings not working when sitting on chairs
- Add different sound for subway chairs (instead of old plastic chair sound)
- Fix bug where cursor would appear on top of the game sometimes
- Fix bug where ambient water audio would play at incorrect places
- Adjusted fall velocity required to spawn splash on water
- Fix puddles to not be as white or shiny on some surfaces
- Make VHS film grain more intense when set to highest values (normal otherwise)
- Add "run in background" setting

### 2025-03-25  Chapter 0 Beta update
The Chapter 0 Beta version is now updated!

Latest update includes new hidden areas and small changes to some old ones. The chapter is now also playable with the 'minimal' lighting setting.

Feel free to give feedback and report all the remaining bugs as the beta testing will be extended until the official release on 21st of April! 🙏

How to access the Chapter 0 beta:

(Currently available for owners of the game here on Steam - Window or Linux - no VR support yet.)
1. Right click the game in Steam and open the Properties window
2. Open Betas-tab
3. Type "chapter0beta" without the quotes into the text field and click the button next to it
4. Click “opt into chapter0beta”
5. Steam should then download the beta build of the game for you
6. You can opt in & out of the beta version from the “Beta participation” drop down menu whenever you like

### 2025-03-21  Release dates for Chapter 0 and PC VR locked in!
Chapter 0
21st April 2025
15:00 CEST / 13:00 UTC

PC VR
30th May 2025
15:00 CEST / 13:00 UTC

Countdowns at poolsthegame.com

Both will be released as free updates to the main game.

Final phase of beta-testing will start next week and last all the way until the release.

Thank you everyone for your continuing support!

### 2025-02-03  POOLS Chapter 0 Beta test is now LIVE!
POOLS Chapter 0 will be released soon, we want to fix all critical issues and re-work/introduce couple of areas.

Currently for owners of the game here on Steam - Window or Linux - no VR support yet.

How to access the Chapter 0 beta

1. Right click the game in Steam and open the Properties window
2. Open Betas-tab
3. Type "chapter0beta" without the quotes into the text field and click the button next to it
4. Click “opt into chapter0beta”
5. Steam should then download the beta build of the game for you
6. You can opt in & out of the beta version from the “Beta participation” drop down menu whenever you like

### 2024-12-16  Update notes (16th Dec 2024) - Fixes, settings and holidays
Hello everyone,

With Christmas just around the corner, it seems that someone inside POOLS has been feeling the holiday spirit.

Apart from decorations, it seems that the certain someone has also left a few gift boxes scattered around the levels. What’s inside? That we do not know (or maybe we don’t want to tell). You’ll need to go down and see what’s been left behind.

Enjoy the festive season in POOLS and we’ll see you all next year.

Full changelog:
- Fix rare bug in chapter 3 where it was possible to get stuck to toilet
- Fix light leaking at tunnel at the end of chapter 2
- Add right shift and right control as alternative keys for running / crouching
- Chapter 2: adjusted the position of one missing art piece for better visibility
- Add input rebindings setting menu
- Add optional winter holiday mode, available during december (only if game has been completed)

### 2024-12-05  VR Beta update - all chapters now available for owners of the game
We're pleased to report that owners of the game now have access to every chapter in VR Beta!

The full release of PC VR mode is scheduled for early 2025. If you want to jump in early, you can do so through our special VR testing branch on Steam. Thanks to everyone who has already tried the VR Beta and left us immensely valuable feedback.

How to access the VR beta in Steam
- Right click the game in Steam and open the Properties window
- Open Betas-tab
- Type "poolsvrpublicbeta" without the quotes into the text field and click the button next to it
- Click “opt into vr-beta-public”
- Steam should then download the VR beta build of the game for you
- You can opt in & out of the beta version from the “Beta participation” drop down menu whenever you like

Note : VR is only available for Windows version at the moment. Unfortunately Unity game engine doesn't support building with OpenXR on Linux.

VR Beta feedback, discussion and bug reports

Feel free to have VR mode related discussion, feedback and thoughts on Steam Forums .

If you wish to leave feedback anonymously, we’ve created a Google Form where you can give your thoughts about the VR mode.

You can also always contact us at our Discord-server or via e-mail at support(at)tensori.fi

We're especially looking for feedback on how the VR mode works with different types of VR devices, such as Valve Index or Pico VR headsets. We’ve developed and tested the game using Meta Quest 2, 3 and a PlayStation VR2 headset on PC, so any comments about the play experience and SteamVR input rebind tool on different devices is incredibly helpful.

The VR mode has a suite of comfort and accessibility settings. We’d love to hear if you are able to find a combination of these settings that allows for a comfortable VR experience. If you’d like to see a new setting added to the VR mode, please let us know about it on this thread, feedback form, Discord-server, or e-mail.

Have fun!
- Tensori

### 2024-11-27  Vote for POOLS in the Steam Awards
Hello everyone!

Thank you some much for all the incredible support. To see that our game has over 3,000 reviews, with a 94% positive rating is mind-blowing.

If you enjoyed POOLS, it would be a blast if you could nominate it for a Steam Award in the Outstanding Visual Style category .

Once again, thank you for all the support.

Until next time,

Your Tensori team

### 2024-11-15  Update notes (14th Nov 2024) - Fixes, tweaks and Steam Community Items
Full changelog:
- Fix issue with the lighting, where lighting looked bad especially from the distance
- Fix falling / ground hit sound constantly playing on stairs with high movement speed
- Add missing electric/buzzing sounds to some lights
- Added Steam Community Items (collect trading cards by playing, combine cards for profile images etc)

### 2024-10-25  PC VR Beta testing has begun
The beta version includes Chapter #1 of the game and is available in the Windows version for all owners of the full game on Steam.

The beta testing will also be available for the Demo version of the game later today or tomorrow so everyone interested has an opportunity to dive in. We’ll post an update and edit this post when the Open Beta can be accessed through the Demo version.

How to access the VR beta in Steam
- Right click the game in Steam and open the Properties window
- Open Betas-tab
- Type "poolsvrpublicbeta" without the quotes into the text field and click the button next to it
- Click “opt into vr-beta-public”
- Steam should then download the VR beta build of the game for you
- You can opt in & out of the beta version from the “Beta participation” drop down menu whenever you like

Note : VR is only available for Windows version at the moment. Unfortunately Unity game engine doesn't support building with OpenXR on Linux.

VR Beta feedback, discussion and bug reports

Feel free to have VR mode related discussion, feedback and thoughts on Steam Forums .

If you wish to leave feedback anonymously, we’ve created a Google Form where you can give your thoughts about the VR mode.

You can also always contact us at our Discord-server or via e-mail at support(at)tensori.fi

We're especially looking for feedback on how the VR mode works with different types of VR devices, such as Valve Index or Pico VR headsets. We’ve developed and tested the game using Meta Quest 2, 3 and a PlayStation VR2 headset on PC, so any comments about the play experience and SteamVR input rebind tool on different devices is incredibly helpful.

The VR mode has a suite of comfort and accessibility settings. We’d love to hear if you are able to find a combination of these settings that allows for a comfortable VR experience. If you’d like to see a new setting added to the VR mode, please let us know about it on this thread, feedback form, Discord-server, or e-mail.

Have fun!
- Tensori

### 2024-10-23  Update notes (23rd Oct 2024) - Going underwater
Apart from new settings and features, this update includes a lot of internal changes for VR, such as improving on how the game looks on lowest graphics settings and adding underwater effects for every pool.

There's now crouching (control key) so feel free to dive underwater where ever you see fit!

VR-beta will begin later this week (hopefully) on our Discord server.

Full changelog:
- Ensure cursor is always visible when its moved
- Add bubbles effect when going underwater
- Add lens wet effects after exiting underwater
- Mac: Fix issue with Steam achievements
- Fix issue with alt-tab sometimes crashing the game
- Add new audio setting called footstep panning, to adjust distance of left/right footsteps from player
- Add console commands for manual saving: "save" and "load"
- Automatically lower resolution and graphics quality if poor performance (for new installs only)
- Update translations
- Add language selection to accessibility settings
- Add "move with mouse click" setting
- Add crouching
- Add walking and running speed sliders to settings
- Unlock post-processing effects to settings after completing the game
- Add "delete" console command to delete spawned objects
- Add underwater view to every pool in game
- Fix rare issue where achievements are not unlocked

PS. New chapter is progressing nicely, and will be likely released with VR later this year

### 2024-09-12  POOLS is coming to PC VR
Hello everyone,

Yes, you’ve read the heading right - POOLS is coming to your PC VR headset. This has been something that a lot of you have requested from us, ever since we released our demo. Being able to bring this to you is a blast and an honour. So, let’s make it official. Watch our POOLS VR trailer below:

Our work on this mode is all possible thanks to your support. We never dreamt that our little experience would be so well received by you all. So this VR update that’s coming, is a gift from us to you. It’ll be available for free to everyone who already has, or will buy POOLS in the future. We hope you’ll enjoy it. And for those of you without a VR headset - don't worry. We haven't forgotten about you either. We'll tell you more in our next updates.

Thanks so much for all your support and we’ll give you all the details on when the update is coming real soon.

Until next time,
- Team Tensori

### 2024-07-22  Jump in and grab a deal. POOLS is now 20% off!
Hello there,

The POOLS Weeklong Steam Sale has just kicked off! Dive in and grab the game at a 20% discount .
The sale ends on July 29th.

See you next time and don’t get lost

Your Tensori Team

https://store.steampowered.com/app/2663530/POOLS/

### 2024-06-14  Update notes (14th Jun 2024) - the Steam Deck update
Another batch of bug fixes and improvements is here! We recently got our hands on a Steam Deck and we have been testing and improving the play experience on the device.

Collaboration with UNIKAT
Added UNIKAT label as co-publisher to Steam page. UNIKAT is a collection of independent, unique, and minimal games. It's brand new venture from Michal Napora who has helped us in marketing. No changes to relationship, we will still operate as an indie company.

General changes
- Added graphical presets dropdown to settings menu
- Fixed a bug where chapter 6 autosave would not get deleted when finishing the chapter
- Adjusted glass material
- Updated localizations
- Changed controller trigger inputs from sprint action to camera zoom in/out actions
- Added camera look sensitivity multiplier to zoom action. Zooming in reduces the look sensitivity linearly depending on the level of zoom.
- Fixed a bug where settings menu dropdown elements would not scroll vertically when using a controller
- Fixed a bug where UI navigation would drop inputs when using a controller's directional pad at low frame rates
- Fixed positions of some spawned objects using "spawn" command from dev console
- Fixed a rare bug where water dripping got stuck in a loop when exiting water
- Loading screen now automatically skips the play button after player has finished chapter 1
- Adjusted camera behavior in water slides:
- In bends, the camera now adapts more strongly to the shape of the slide and anticipates the player's future movement path. This improves the visual presentation of those spots where the camera would look straight ahead at a wall instead of the incoming path.
- Added bloom lens dirt effect toggle to the graphics settings menu
- Fixed incorrect controller button icons in settings menu when using certain Xbox controllers
- Fixed a bug where player could get stuck in air when walking on a ledge

Steam Deck
- Steam Deck has these custom graphical presets:
- Performance (60fps)
- Balanced (40fps)
- Quality (30fps)
- Added Steam Deck input icons to settings screen

We are also now looking into performance optimizations for "interactive water" setting to allow Steam Deck users to enable it without tanking the performance.

Linux
- Fixed missing audio output on some Linux devices
- Fixed video file playback (.mp4 format was not supported)

### 2024-05-31  The POOLS Soundtrack is now available to buy
You can now sink into the sounds and ambience of POOLS no matter where you are, where you go, and what you’re doing.

These soundscapes were created by four amazing artists: Erik Nyholm, Mikko Tarmia, Sjellos & tohmei, Jackson Derby. Without their work, POOLS would not be the experience that it is today.

You can buy the soundtrack right here:
https://store.steampowered.com/app/2976480/POOLS_Soundtrack/

And as always, thank you for your support.

Your Tensori Team

### 2024-05-21  Update notes (21st May 2024)
New additions
- Rebuilt the settings menu with categories, reset to default functionality and more
- Added a volume slider for player character's breathing sounds
- Added a slider for player movement acceleration / smoothing
- Added an experimental setting for barefoot footstep sounds - feedback is appreciated :)
- Added toilet flush sound as a rare event

Bug fixes and improvements
- Adjusted lighting in chapter 6
- Fixed a bug where autosave would not load correctly in chapter 6
- Fixed multiple issues with occlusion culling, mesh LODs and asset placement throughout the game
- Fixed a rare bug where player could get stuck on a chair
- Improved chair enter / exit logic
- Fixed a visual glitch when sitting on some chairs
- Fixed a bug where water splash effects would not trigger when entering a water body at a high speed
- Fixed a player gaze detection related bug in chapter 6
- Adjusted player camera near clipping plane -> fixes a bug where players could see through geometry when playing with a high FOV or ultrawide aspect ratio

### 2024-05-04  Thank you
First week after launch is now behind us, and what can we say - the launch was successful, beyond all our expectations.

The amount of positive reviews and feedback we've received so far is absolutely overwhelming.

We are really grateful to all contributors, Beta testers, Patreon supporters, content creators, journalists, reviewers, everyone in our discord and everyone who have bought the game.

We will continue development of POOLS and post updates.

Thank you everyone for your support.

To celebrate, let's enjoy cake with these distinguished gentlemen.
There is a cake, it's just behind the camera. We promise.

PS. The thumbnail screenshot for this Steam announcement was by our dedicated fan - JANITOR.
Here is the original:
https://steamcommunity.com/sharedfiles/filedetails/?id=3237987385

### 2024-04-29  Update notes (29th Apr 2024)
- Added dynamic ambient water surface movement / wave sounds
- Updated the activation conditions of some achievements making them less annoying to unlock
- Slight adjustments to audio mixing for some environmental sounds in chapter 2 and chapter 6
- Fixed a bug where saved screen resolution setting would not load correctly when starting the game application
- Fixed a bug where screen resolution would change to the highest supported refresh rate of the selected resolution when loading into a chapter
- Fixed a bug in chapter 3 where the player could climb and get stuck on the slide at the start
- Fixed a bug in chapter 6 where the player could get stuck behind a safety railing

### 2024-04-28  Update notes (28th Apr 2024)
- Fixed a bug where "Invert y-axis" setting would be ignored when starting a new chapter
- Fixed a bug where frame rate limit selection would not be saved when modifying the setting from main menu screen
- Fixed a bug in chapter 2 where players could walk up inside a yellow slide and get stuck
- Enabled V-sync by default for new players
- Default lighting quality setting updated from "High" to "Medium" for new players
- Frame rate limit dropdown menu is now not interactable if V-sync is enabled
- Adjusted objects positions in chapter 6 to prevent clipping

Notes about V-sync and target frame rate:
In main menu screen, V-sync is disabled by default and target frame is locked to 60. This is intended behavior to prevent unnecessary system load.
In loading screens, V-sync is disabled by default and target frame is locked to 30.

If V-sync is enabled, the game's target frame rate is determined by the window mode setting and display resolution setting:
- Fullscreen : target frame rate is current display resolution selection's maximum refresh rate
- Borderless windowed and windowed : target frame rate is the maximum supported refresh rate of your display regardless of the resolution selection

### 2024-04-27  Update notes (27th Apr 2024)
- Adjusted German translation
- Fixed a bug where player could climb along the edge of the double spiral slide and get stuck in Chapter 2
- Fixed a situation where player would teleport back to a ladder after camera rewind sequence ends in Chapter 4
- Fixed a possible way to go out of bounds and get stuck in Chapter 5
- Fixed a bug where "Error In Production" achievement was practically impossible to unlock

### 2024-04-26  Hotfix for Steam language selection
- fixed an issue where English language selection would be ignored and the game would default to system language

### 2024-04-26  Update notes (26th Apr 2024)
- removed one potential cause for false positives in malware detections - removed all Application.OpenURL calls from game code
- fixed two locations in chapter 2 where the player could get stuck

### 2024-04-26   POOLS is now available to play!
Hello there,

Today, our little team has released our very first game. POOLS is now available to play on Steam. To be able to say those words is an absolute blast.

To all of you who have supported us throughout this time, our friends, family and you, beautiful online people, thank you so much for your words of encouragement, comments, and feedback. Without you all, this would’ve been a very lonesome development.

We hope you’ll have a wonderfully eerie time in POOLS.

Yours,

The whole Tensori Team

https://store.steampowered.com/app/2663530/POOLS/

### 2024-04-26  POOLS Release Stream of Chapter 1 & 2!
As POOLS is releasing very soon, we want to stream the first 2 chapters for you to see what our game is all about.
Come and experience it together with us.

Tensori

### 2024-04-22  POOLS event at Beijing, China
This Friday, 26th April 2024, POOLS will be released on Steam. We are excited to invite you to a live event on the same day, starting around 19:30 which will be held in Moi restaurant in Beijing, China . Giveaway and limited edition gifts will be hand out at the same time.

Restaurant will be closed for the duration for the event, 19:30 - 22:00 Beijing time. Game will be released after the event, around 22:00-23:00 Beijing time.

Event is free to attend, food and drinks can be bought the restaurant during the event.

Big thank you to Jiayi Li for generously organizing the event, and Vesa Niskanen from Moi restaurant for generously providing the restaurant for the event.

### 2024-03-30  Update: Puddles, settings, tweaks and fixes
Here are the changes from yesterdays update (and from 2 previous ones we forgot to mention here)

March 29th Changelog:
- Added teaser video to Demo (spoilers from chapters 2-6)
- Player leaves puddles of water behind after exiting pool
- Dropping water makes sounds after exiting pool
- Slower movement speed on stairs
- Added subtle camera shaking
- Made head bobbing into a slider instead of toggle
- Added DLSS upscaling support
- Added collision audio to floating rubber ducks
- Added far depth of field distance dynamic adjustment
- Added some translations to settings / credits menus
- Updated settings menu dropdown styling

March 19th Changelog:
- Added "route number signs" around the level (we'd appreciate feedback on this)
- Fixed a bug where you could clip through map behind the red slide
- Added automatic rewind as a backup if player ever falls through map
- Fixed clipping through walls
- Limited framerate to 30 during MainMenu and LoadingScene
- No footstep sounds / bobbing when moving against wall
- Added "None" to lighting settings for very low end computers
- Disabled spawning exit signs

March 11st Changelog:
- interactable water (can be set off for performance)
- brightness setting
- chromatic aberration setting
- lens distortion setting
- vhs film grain setting
- anti-aliasing setting
- ambient occlusion setting
- lighting adjustments

### 2024-03-26  Release date: 26th April
Wohoo let's have a POOL-party !

All 6 chapters are now ready and we are now busy doing a lot of polishing and finishing touches.

POOLS will be released after 30 days - on 26th April.

Exact time:
17:00 / 5pm EET / Eastern European Time / Helsinki, Finland
11:00 / 11am EDT / Eastern Daylight Time / New York, USA
23:00 / 11pm Beijing, China
00:37 / 12:37am Tokyo, Japan / Seoul, South Korea

PS. We made a countdown on the games website:
poolsthegame.com

### 2024-02-23  Update: Fixes and tweaks
Yesterday we made a quick update, main reason was that it was possible to get stuck on some areas. It's frustrating to get stuck ːsteamfacepalmː This should hopefully fix it!

Changelog:
- Fixed a bug where player can get stuck in the bottom of the large hole
- Add air vents around the level
- Spawn exit signs after a while to help navigate if lost
- Unusable ladders get visually broken now
- Ducks in labyrinth floating, previously stationary
- Added "back" button to in-game settings menu
- Added colliders to prevent player from going out of bounds

### 2024-02-16  Update: Chairs and Settings
Chapters 1-4 are ready and Chapter 5 is nearing completion.
For the full release we are still aiming for April 2024

Changelog:
- Fixed VSYNC setting
- Added camera bobbing setting
- Added invert Y axis setting
- Added FOV setting
- Player can now sit on chairs

### 2024-01-23  Update: Devlog2
Changelog :
- New audio system including dynamic reverb & sound occlusion:
echoes are dependent on room size and sounds from other rooms
bounce realistically
- New footstep and water sounds
- Water sounds are dependent on water depth
- Small updates to the demo level design
- Character controller updates
- Improved stair mechanics
- Added camera sway when player is running
- Added camera & sound effects if player falls to ground or water
- Completely new ladder climbing mechanics
- Updated main menu visuals
- Improved main menu navigation with a gamepad
- Added low / medium / high settings for lighting quality
- Fixed known bugs

Devlog2 :

Chapters 2 and 3 are now fully complete. We are working on Chapter 4 at the moment.

We are planning release on April 2024.

Also includes footage from many systems we are working on to enhance immersion.

### 2023-12-16  Update: Fixes, tweaks and ladders
Chapter 2 is ready and we are currently working on Chapter 3. Here is our latest devlog from 2 weeks ago (minor spoiler): https://www.youtube.com/watch?v=3LhD4lESI-8

For the full release we are aiming for April 2024

Patch 1 / 10th November 2023:
- Added colliders to prevent player from falling in areas they can get stuck in
- Fixed Menu & Settings brightness to be more readable
- Updated the Discord-invite link found in game to permanent one

Patch 2 / 16th November 2023:
- Full gamepad support added (tested with Xbox One -controller on Windows 10)
- Player can now fall in the large hole with a springboard in one of the rooms
- Improved main menu & settings page readability

Patch 3 / 20th November 2023:
- Updated Discord-invite link
- Sound effects synchronized in the end of the demo
- Player can now climb the short ladders in one of the rooms

Patch 4 / 16th December 2023:
- Now available on macOS
- New graphics settings in the settings menu, including FSR which can improve performance
- Adjusted camera depth of field near walls to create camera focus effect
- Adjusted move speed based on camera direction
- If users language not english, remove english text from the end of the Level 1
- Updated some ladders in Level 1
- Moved misleading exit signs at the end
- Fixed bug at the end of Level 1 which caused re-trigger of an certain event
- Fixed minor bug at the end of Level 1 that would occur if player would pause in the middle of the fall
- Included version number

Patch 5 / 18th December 2023:
- Fixed some bugs that occurred after the last update
- New "rewind" mechanic when player falls in the large hole mid level
- Player can now climb into any pool with ladders
- New scary ladders effect
