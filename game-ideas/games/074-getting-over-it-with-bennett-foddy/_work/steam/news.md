# Announcements and patch notes, app 240720
Source: https://store.steampowered.com/news/app/240720/ , read 2026-12-25. 8 posts, newest first.

## List
- 2026-12-11  Patch 1.86, December 11 2026
- 2025-09-24  Baby Steps is Out!
- 2022-01-29  Minor bugfix for M1 macs
- 2022-01-06  Patch notes v 1.7, Jan 6 2022
- 2021-05-17  Update notes for May 17th, 2021 (tiny issue)
- 2021-05-16  Update notes for May 16 2021 (very minor changes)
- 2021-05-11  Version 1.6 Patch Notes
- 2019-02-28  APE OUT release announcement

## Texts (long ones shortened)

### 2026-12-11  Patch 1.86, December 11 2026
This build is mainly a compatibility and bugfix update to ensure the game keeps running on future computers and operating systems. If this build is bad for you in some way I didn’t foresee, or if you need to run with old mods that haven't been updated, you can roll back to 1.7 by clicking ‘betas’ and typing the password ‘nakedmaninapot’, choose the ‘1.70’ branch.

Changes:
- Fixed a few small bugs (including old ones related to restoring saves)
- Added cloud saves.
- If you need to edit your saves for some reason, they are no longer in the Windows registry. On Windows, they'll be at C:/Users/<Username>/AppData/LocalLow/Bennett Foddy/Getting Over It/SaveSystem/.
- Downscaled some overly large textures to save memory and made a couple of optimizations for slightly increased frame rate.
- Support DX12 on windows, Metal on mac, Vulkan on Linux. DX12 doesn’t work great through Proton, if you're running the Windows version on Linux for some reason, so I added a launch option to use DX11 if you need it.
- Changed how shaders preload (this has to do with the Unity upgrade), should make the game load faster and be a bit less hitchy.
- Did something about the game over screen, trying to memorialize the chat room even though realistically Im not able to keep it running.
- Folks asked me to make it so the in-game timer stops when you hit the credits, so I did that.

In theory the gameplay shouldn't have changed at all, as I didn't touch any of that code (and I prefer not to, for historical reasons), and the kind folks on the speedrunning discord have told me it feels right. But let me know if there are problems we didn't find!

### 2025-09-24  Baby Steps is Out!
Hello Getting Over it Fans I wanted to let you know that the game we've been working on since 2019 is finally out - Baby Steps, a challenging game about hiking with a lot of same flavor as Getting Over It. The basic gameplay idea is that you walk up a mountain - only, you control your feet manually using the mouse buttons or the triggers on a controller. We were able to create some truly diabolical level design challenges within that system, and they're all hidden within a really large expansive open world. I'm also back in the saddle as a voice actor for this one - in fact, I'm voicing seven different characters in the game across over 90 minutes of cutscenes. You can skip them of course but... even that may turn out to be harder than you think. This has been a real labor of love for me and my teammates Gabe and Maxi, but I hope you will enjoy playing it as much as we have over the years. You can get it on steam here: Buy it now

Thanks as always for your support! Bennett

### 2022-01-29  Minor bugfix for M1 macs
If you were running the game on an M1 mac, it would've crashed at the end of the game and failed to post a Steam achievement. That's fixed now.

Sadly the secret at the end of the game doesn't work on M1 macs. That's beyond my control, so if it's important to you, run in Rosetta mode.

### 2022-01-06  Patch notes v 1.7, Jan 6 2022
Korean subtitles should work again. Sorry about that!

### 2021-05-17  Update notes for May 17th, 2021 (tiny issue)
There was a teeny little unintentional spike on the floor collider at orange hell, some people were getting stuck on it. Fixed.

### 2021-05-16  Update notes for May 16 2021 (very minor changes)
- Ctrl-R speedrunner reset key no longer works if it's the player's first run.
- You can't accidentally start a game while the settings menu is up.

### 2021-05-11  Version 1.6 Patch Notes
Version 1.6. This is mainly a big compatibility update to new version of Unity, should help the game to run on newer hardware (including Apple M1) and also produce smoother gameplay. Thanks to the Discord community for helping to test it and iron out bugs.

As always, the older versions are still there on Steam if you prefer them. Go to the properties for the game, go to the betas tab, type password 'nakedmaninapot' and choose the version you want (the previous version was 1.599).

Detailed changes:
- Build is signed for running on newer versions of MacOS
- Small change to the shape of the pot collider that should reduce the incidence of the pot unexpectedly gripping to the world, especially on slopes. I tested this with the speedrunning community, seems it shouldn’t have a major impact on feel, just make the game a tiny bit more consistent.
- Finally fixed the rare save game bug, I hope
- Finally fixed the perf issue with the particles near the antenna
- Couple of extra little spots where the hammer could get stuck (barrel and toilet) fixed. It's never going to be perfect, though!
- Fix an issue where going from back to the settings menu would revert language to English
- Maybe a couple other things, I forget.

### 2019-02-28  APE OUT release announcement
Hey everyone,

It's been a year and a half since I launched Getting Over It with Bennett Foddy , and today I'm able to share the release of APE OUT , which is one of the things I've been working on since then. This time it's not a 'Bennett Foddy' game, but something I've been working on with two of my good friends, as an artist and level designer.

Here's the official description from Devolver:
APE OUT is a wildly intense and colorfully stylized smash ‘em up about primal escape, rhythmic violence, and frenetic jazz. Build up nearly unstoppable momentum and use your captors as both weapons and shields to crush everyone on your procedurally generated path to freedom.

Well anyway, I'm obviously biased but I love this game - and I think if you like Getting Over It you'll probably like this one too. The designer, Gabe, is not as cruel as I am but it is pretty close.

You can get it on Steam:

https://store.steampowered.com/app/447150/APE_OUT/
Or check out the launch trailer here.

https://youtu.be/inL630qzCnI
