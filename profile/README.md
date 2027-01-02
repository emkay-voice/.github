<p align="center"><img src="https://emkay.ai/icon.svg" width="120" alt=""></p>

<h1 align="center">Emkay</h1>

<p align="center"><b>A stock <a href="https://openvoiceos.org">OpenVoiceOS</a> voice assistant, running in your browser.</b><br>
Phone, tablet, PC or TV – nothing to install. Or on a Mycroft Mark II or a Raspberry Pi of its own.</p>

<p align="center"><a href="https://app.emkay.ai/"><b>Open Emkay</b></a> · <a href="https://emkay.ai/">emkay.ai</a> · <a href="https://emkay.ai/manual/">Manual</a> · <a href="https://emkay.ai/teachers/">Teachers</a> · <a href="https://emkay.ai/home/">Emkay Home</a> · <a href="https://store.emkay.ai/">Skill store</a> · <a href="https://my.emkay.ai/">My Emkay</a> · <a href="https://dev.emkay.ai/">Emkay Dev</a> · <a href="https://blocks.emkay.ai/">Emkay Blocks</a> · <a href="https://dev.emkay.ai/terminal/">Emkay Terminal</a> · <a href="https://github.com/orgs/emkay-voice/discussions">Discussions</a> · <a href="https://github.com/emkay-voice/emkay">Source</a> · <a href="https://huggingface.co/Emkay-Voice">Models</a></p>

---

## What Emkay is

Emkay is OpenVoiceOS – core, skills, the GUI and the OVOS control panel – compiled to WebAssembly
with [Pyodide](https://pyodide.org) and running inside a web page. Open a link, and the phone, tablet
or TV in front of you is a voice assistant. No app store, no sideloading.

Its screen is [ovos-gui-web](https://github.com/emkay-voice/ovos-gui-web): a GUI-1 client written for
the web, in a few kilobytes. It draws Emkay's face – round eyes that look up while thinking, blink
and smile – and the skills' own pages, and what Emkay says comes in a speech bubble from the face,
so a child can read along. Faces are packs: Emkay's own, visage's from the Mark II Kickstarter, the
Mark 1 and more.

The browser is the hardware: microphone, speaker, location, sensors and camera each answer OVOS the
way a device's PHAL plugin does. Everything else is the same OpenVoiceOS an
[ovos-installer](https://github.com/OpenVoiceOS/ovos-installer) device gets – same skills, same
intent pipeline, same settings – and skills install the usual way.

**"Emkay" is "MK" said out loud**, a nod to Mycroft's Mark I and Mark II.

### Close to OVOS

Emkay is built on and inspired by OpenVoiceOS, and stays as close to stock as it can. Where the
browser needs something a device does not, it is done the OVOS way: as an ordinary plugin or skill
in its own repository, named like any other OVOS package, that anyone can use outside Emkay.
Skills only send bus messages; a PHAL plugin does the device part, so the same features can come to
other hardware.

### Privacy built in

- **Network log** – everything Emkay contacts, by day and service, viewable and downloadable from the menu.
- **Local only** – "go offline" and speech recognition and voice run on the device; nothing you say leaves it.
- **On-device speech** – Whisper speech recognition and Piper voices in the browser (WebAssembly/WebGPU).
- **Ask it** – "what went out today?" answers from the log, by voice.

**Status: early alpha.** Thirteen languages. On-device speech recognition and voices, Emkay's own
wake word "Hey Emkay", skills from the control panel and the store. Emkay can think in three
places – ⚙ → *Where should Emkay think?*: on the device, in the house with **Emkay Home**
(HiveMind), or with **Home Assistant** (an Assist satellite). Short, current facts come from
Wikidata, the horoscope and the OpenVoiceOS blog are read aloud, and Emkay has started making
music: it sings – autotuned onto the melody, with a band behind it – plays karaoke, and leads a
jam band by voice, all made on the device. And it plays games: voice adventures – like
*Emkay in Space* and the big *Emkay's Quest* – and games of another kind, *Pixman*, *Star
Patrol* and *Draw and Guess*, with pictures on the screen and the jam band playing along.
Anything you can ask can also wait: "tell me the weather every weekday at 7", "when the front
door opens, turn on the hallway light".

Emkay also comes as an image for the device itself – a **Mycroft Mark II** or a **Raspberry Pi** –
with the same skills, hearing and speaking on the device: write it to a USB stick or an SD card,
turn it on, and it says hello. A small one, like the Mark II, lets an Emkay Home or a Home Assistant
think for it. Want to build one? [emkay.ai/makers](https://emkay.ai/makers/) has the parts.

### Home Assistant

⚙ → *Where should Emkay think?* → *Connect to my Home Assistant*: one login on Home Assistant's
own page, no token. Lights and heating by voice through Assist, and Emkay shows up in Home
Assistant as a device of its own – volume, listening on and off, "say", its control panel's
settings. With Emkay Home, the house and every Emkay in it. On the Home Assistant side it is the
[OpenVoiceOS integration](https://github.com/emkay-voice/ha-ovos-integration), which works for any
OpenVoiceOS.

### The home

Every brand in the house in one home, by voice: IKEA DIRIGERA, Philips Hue, Shelly, openHAB, Homey Pro,
Hubitat, Zigbee2MQTT, LK IHC and Home Assistant side by side – lights, heat, blinds and what's happening –
and everything stays in the house. "Turn off the light" means the room the Emkay stands in; with two
ceiling lamps it asks which one; water and smoke are always said, on every Emkay. Every brand comes with
Emkay Home: on the control panel's page *Home* you find and pair your hub, or choose it and fill in its
address and key – no settings files. Rooms and names on the same page. It runs in
Emkay Home, and works on any OpenVoiceOS. It is not a new Home Assistant: no dashboards or automations in
it – automations you make yourself, as a skill, in Emkay Blocks.

### My Emkay

The Emkay on the work PC, the one in the living room and the old tablet in the bedroom are one
Emkay: three workouts in the bedroom this morning, so the one at work is number four; change the
coach's music at work, and the bedroom has it too. They are synced, not connected – each works on
its own and catches up when it can – and they meet in a place you choose (a private GitHub
repository, or your own Nextcloud), every device writing only its own file, sealed with a key only
your devices have. No Emkay Home or Home Assistant needed, and no server of ours. Skills are never
copied between them – an old tablet can't take what a PC can – they are in your library, and you
choose which device gets which, from [my.emkay.ai](https://my.emkay.ai/): your devices, their
skills and settings, in any browser, with no account.

### Calendar, lists and schedules

The family's calendar, the shopping list and the school week, by voice: "what are we doing
today?", "put milk on the shopping list", "what does Emil have tomorrow?". Yours follow you to all
your devices through My Emkay; the household's live in Emkay Home, alongside yours. Calendars come
from where they already are – sources are plugins: calendar addresses (ICS) such as the school's,
the sports club's or the bin collection, a CalDAV server (Nextcloud, iCloud, Fastmail …), or
everything Home Assistant already has – Google, Microsoft 365, Todoist, Bring!.

### Who is home

"Who is home?", "is the internet down?", "is the printer on the network?" – Emkay Home looks at
the house's network, which a browser can't. Follow the phones that go with a person, give each the
name the family uses, and Emkay knows when someone comes home or leaves – and so can a skill made in
Emkay Blocks. When the internet goes, it says whether it is the router or the provider. Nothing is
followed until you choose it, and nothing is sent out.

### Sharing in the house

Each Emkay thinks for itself, but can borrow from another device in the house what a browser
can't do – the home's lights, a MIDI keyboard, or the house's larger assistant once you turn it on –
over the local network only, with no server. A middle way between an Emkay on its own and a
HiveMind satellite.

### Emkay teaches

Not just games with a school theme: patient teachers by voice for **maths, reading, languages, AI,
code, copyright, religion, cooking, science, space, health and teeth** – and calm talks about the brain,
children's rights and the body. They are also what Emkay knows: ask what a fraction is, and you don't
get a line from a lexicon – the teacher explains it at your level and shows it on the board. Emkay
shows how, does one together with you, lets you practise, explains the mistake and brings the topic
back a few days later so it sticks – everyone at their own level, grade by grade from pre-school to
grade 10, with guides for parents and school teachers to check it by. Or ask it for **homework help**
("how do I work out 47 times 23?"). Every teacher has a safety layer for when someone tells something
serious, and a calm mode for anyone who needs it. Learners and their progress stay on the device. All
the teachers are in the [store](https://store.emkay.ai/) or will be very soon, and **none of them has
been reviewed by people who know the field yet** – read [Learning with Emkay](https://emkay.ai/manual/12-learning.html)
and [the teachers](https://emkay.ai/teachers/).

## Repositories

### The app

| Repository | What it is |
|---|---|
| [emkay](https://github.com/emkay-voice/emkay) | the app: OpenVoiceOS in the browser, served at [app.emkay.ai](https://app.emkay.ai/) |
| [emkay-home](https://github.com/emkay-voice/emkay-home) | Emkay Home, the OpenVoiceOS for the house – every Emkay can be its satellite; one line installs it, a QR code adds a device ([emkay.ai/home](https://emkay.ai/home/)) |
| [emkay-home-bootable](https://github.com/emkay-voice/emkay-home-bootable) | Emkay Home ready to write to an SD card, a USB stick or a disk: a Raspberry Pi image and a PC/VM image that become the house on first boot |
| [emkay-home-portable](https://github.com/emkay-voice/emkay-home-portable) | Emkay Home on the computer you already have: Start and Stop launchers for Windows (WSL 2), macOS (Lima) and Linux |
| [my](https://github.com/emkay-voice/my) | My Emkay, [my.emkay.ai](https://my.emkay.ai/) – your Emkays as one: the devices, the skills on each, your library of skills and their settings, in any browser; log in by scanning a device's QR code |
| [store](https://github.com/emkay-voice/store) | the Emkay skill store, [store.emkay.ai](https://store.emkay.ai/) – complete, working skills only, tested every night, installed straight into your Emkay |
| [emkay-voice.github.io](https://github.com/emkay-voice/emkay-voice.github.io) | the project page, [emkay.ai](https://emkay.ai/) |
| [media](https://github.com/emkay-voice/media) | Emkay's videos and recordings – the promo film, demos and Emkay's songs – and how they are made ([emkay.ai/media](https://emkay.ai/media/)) |
| [ovos-gui-web](https://github.com/emkay-voice/ovos-gui-web) | the screen: a web-native GUI-1 client – the face, speech bubbles, the skills' pages, the media player – with faces as packs; Emkay's only screen, and it works on any OpenVoiceOS ([demo](https://emkay.ai/ovos-gui-web/), alpha) |
| [ovos-gui-tui](https://github.com/emkay-voice/ovos-gui-tui) | the screen in a terminal: a GUI-1 client with the face in half blocks – Emkay's and the Mark 1's – and its speech bubbles, kept simple as a reference for GUI-1; works on any OpenVoiceOS |
| [nugget](https://github.com/emkay-voice/nugget) | OVOS Klondike Nugget – a paper about OpenVoiceOS: new skills and plugins, changes you may notice, and what moved on the channels. emkay.ai/nugget |
| [news](https://github.com/emkay-voice/news) | Emkay Out Loud – the news about Emkay, hosted by Emkay itself: what your voice assistant learned this month, and what to say to try it. In the making |
| [books](https://github.com/emkay-voice/books) | books.emkay.ai – the short address of the books about OpenVoiceOS and Emkay |
| [channel-watch](https://github.com/emkay-voice/channel-watch) | every night: do all the channels in Emkay's television and radio sources still send? |
| [profiles](https://github.com/emkay-voice/profiles) | ready-made Emkays for a purpose – demos, the teachers at each level, kiosks – started with one link. emkay.ai/profiles |
| [test](https://github.com/emkay-voice/test) | Emkay's test builds: the newest of each open pull request, on test.emkay.ai |

### The manual and the design

| Repository | What it is |
|---|---|
| [manual](https://github.com/emkay-voice/manual) | the Emkay family – a manual: the idea, how the parts fit together, and every skill and plugin ([emkay.ai/manual](https://emkay.ai/manual/)) |
| [technical-manual](https://github.com/emkay-voice/technical-manual) | the technical manual – complete rather than easy: every component, every bus message (who sends it, who hears it, its data), every setting, made from the code every night, with a Health page that turns what doesn't agree into issues ([emkay.ai/technical-manual](https://emkay.ai/technical-manual/)) |
| [design](https://github.com/emkay-voice/design) | how emkay-voice does things: the design guide for its skills and plugins – icons, README, skill.json, pyproject, repos – with the icon tool and a daily audit |

### The home – every brand in one home

| Repository | What it is |
|---|---|
| [ovos-PHAL-plugin-home](https://github.com/emkay-voice/ovos-PHAL-plugin-home) | the home: one contract on the bus for rooms, devices, scenes and events, whatever brands it is made of ([SPEC.md](https://github.com/emkay-voice/ovos-PHAL-plugin-home/blob/main/SPEC.md)), with the control panel's page *Home* |
| [ovos-skill-home](https://github.com/emkay-voice/ovos-skill-home) | the home by voice: lights, heat, blinds, scenes, "is the door open", and what happens in the house |
| [ovos-skill-home-panel](https://github.com/emkay-voice/ovos-skill-home-panel) | the home's buttons on the screen: the room you are in first, then *Right now*, the scenes, the other rooms and the whole house – swiped, tapped to turn things on and off; can be a screensaver |
| [ovos-home-plugin-homeassistant](https://github.com/emkay-voice/ovos-home-plugin-homeassistant) | Home Assistant as a brand: what it exposes to voice assistants, its areas and aliases – with the login the device already has |
| [ovos-home-plugin-dirigera](https://github.com/emkay-voice/ovos-home-plugin-dirigera) | IKEA DIRIGERA: lights, outlets, blinds, air purifiers, sensors, remotes, rooms and scenes – paired with the hub's button |
| [ovos-home-plugin-hue](https://github.com/emkay-voice/ovos-home-plugin-hue) | Philips Hue: lights with colour, rooms, scenes, sensors and switches, over the bridge's own local API |
| [ovos-home-plugin-shelly](https://github.com/emkay-voice/ovos-home-plugin-shelly) | Shelly: relays, plugs, dimmers, covers and sensors behind the switches you already have – found on the network |
| [ovos-home-plugin-openhab](https://github.com/emkay-voice/ovos-home-plugin-openhab) | openHAB: its semantic model – locations, equipment and points – over its REST API and event stream; found on the network |
| [ovos-home-plugin-homey](https://github.com/emkay-voice/ovos-home-plugin-homey) | Homey Pro: its devices and zones, over the local Web API with an API key |
| [ovos-home-plugin-hubitat](https://github.com/emkay-voice/ovos-home-plugin-hubitat) | Hubitat Elevation: the devices you give Maker API, with their rooms – Maker API and the hub's event socket |
| [ovos-home-plugin-zigbee2mqtt](https://github.com/emkay-voice/ovos-home-plugin-zigbee2mqtt) | Zigbee2MQTT: Zigbee lights, sensors, remotes and group scenes without the vendors' bridges, over your own MQTT broker |
| [ovos-home-plugin-ihc](https://github.com/emkay-voice/ovos-home-plugin-ihc) | LK IHC: the lights, outlets and sensors of an IHC installation, with the project's rooms |
| [ovos-home-plugin-demo](https://github.com/emkay-voice/ovos-home-plugin-demo) | a demo house that isn't there – for trying it, tests, Emkay Dev and skill makers |

### Calendar, lists and schedules

| Repository | What it is |
|---|---|
| [ovos-PHAL-plugin-calendar](https://github.com/emkay-voice/ovos-PHAL-plugin-calendar) | the household's calendars, lists and schedules: one contract on the bus, a manager, and sources as plugins – a house lends it to its devices with peers |
| [ovos-calendar-plugin-ics](https://github.com/emkay-voice/ovos-calendar-plugin-ics) | calendar addresses (ICS, webcal) – the school's, the sports club's, the bin collection, the holidays |
| [ovos-calendar-plugin-caldav](https://github.com/emkay-voice/ovos-calendar-plugin-caldav) | CalDAV calendars and task lists straight from the server – Nextcloud, iCloud, Fastmail, Radicale and more – read and write, for a house without Home Assistant |
| [ovos-calendar-plugin-homeassistant](https://github.com/emkay-voice/ovos-calendar-plugin-homeassistant) | Home Assistant's calendars and to-do lists – and with them Google, Microsoft 365, Todoist, Bring! – read and write, with the login the device already has |
| [ovos-calendar-plugin-sync](https://github.com/emkay-voice/ovos-calendar-plugin-sync) | your own calendars, schedules and lists on every device of yours, through My Emkay – no server |
| [ovos-skill-calendar](https://github.com/emkay-voice/ovos-skill-calendar) | the calendar by voice – what are we doing today, put an appointment in, when is it, cancel it |
| [ovos-skill-lists](https://github.com/emkay-voice/ovos-skill-lists) | the shopping list and any other list by voice – yours on all your devices, or the family's shared one |
| [ovos-skill-schedule](https://github.com/emkay-voice/ovos-skill-schedule) | schedules by voice – the school week, work shifts, training: what does Emil have tomorrow, when is he done |

### Emkay Dev – make a skill

[Emkay Dev](https://dev.emkay.ai/) is the way from using Emkay to making it: **Emkay Blocks**, where
you put blocks together like Scratch, and **Emkay Code**, the same in VS Code – both make an
OpenVoiceOS skill and let you hear Emkay answer it at once. A skill made in Blocks is real Python, and
it opens in Code when you want more. And for those who love a shell, **Emkay Terminal** goes all the
way in: a terminal into the running Emkay.
Skills others have made are in the [gallery](https://dev.emkay.ai/gallery/).

| Repository | What it is |
|---|---|
| [dev](https://github.com/emkay-voice/dev) | [dev.emkay.ai](https://dev.emkay.ai/): how to make a skill, step by step, the gallery and the templates |
| [blocks](https://github.com/emkay-voice/blocks) | Emkay Blocks, [blocks.emkay.ai](https://blocks.emkay.ai/): a skill from blocks – say, ask, show, listen, time and date, music, reading, settings, the house – with a teacher that explains each block, in twelve languages |
| [code](https://github.com/emkay-voice/code) | Emkay Code: Emkay next to your code in VS Code, also in vscode.dev – new skill, run, test, add a language ([Marketplace](https://marketplace.visualstudio.com/items?itemName=emkay-voice.emkay-code) and [Open VSX](https://open-vsx.org/extension/emkay-voice/emkay-code)) |
| [terminal](https://github.com/emkay-voice/terminal) | Emkay Terminal, [dev.emkay.ai/terminal](https://dev.emkay.ai/terminal/): a terminal into the Emkay that is running – files, logs, OVOS' own tools, the bus, `pip`, `git` and `xray` – in Emkay, in Emkay Code and on Emkay Home; nothing to install ([the manual's chapter](https://emkay.ai/manual/16-terminal.html), alpha) |
| [ovos-routing-judge](https://github.com/emkay-voice/ovos-routing-judge) | who took an utterance, and was it the right skill? – the judge behind Emkay Dev's and the store's tests |
| [ovos-bus-names](https://github.com/emkay-voice/ovos-bus-names) | hear a bus message under both its names – the Mycroft-era one and the new `ovos.*` one – and run once, on every release channel (Python and JavaScript, alpha) |
| [ovos-prospector](https://github.com/emkay-voice/ovos-prospector) | OpenVoiceOS' whole ecosystem as answers – [OVOS Atlas](https://emkay.ai/atlas/) and [Klondike](https://emkay.ai/klondike/) – as an MCP server, for skills and your own code (alpha) |
| [atlas](https://github.com/emkay-voice/atlas) | OVOS Atlas, [emkay.ai/atlas](https://emkay.ai/atlas/): a map of the whole OpenVoiceOS ecosystem, made from the code every night – every repo's bus messages and settings, and how they fit together |
| [klondike](https://github.com/emkay-voice/klondike) | OVOS Klondike Mercantile, [emkay.ai/klondike](https://emkay.ai/klondike/): every OVOS skill, plugin and tool found on GitHub, checked against PyPI, releases and OVOS Localize |

Made in Emkay Blocks – each example opens in Blocks, and is a template in Emkay Code too:

| Repository | What it shows |
|---|---|
| [ovos-skill-christmas-countdown-example](https://github.com/emkay-voice/ovos-skill-christmas-countdown-example) | days until Christmas Eve – and Merry Christmas by itself on the day |
| [ovos-skill-nice-to-meet-you-example](https://github.com/emkay-voice/ovos-skill-nice-to-meet-you-example) | asks your name and remembers it |
| [ovos-skill-counter-example](https://github.com/emkay-voice/ovos-skill-counter-example) | a counter – a variable that stays between sentences |
| [ovos-skill-dice-example](https://github.com/emkay-voice/ovos-skill-dice-example) | roll a dice – with a block of its own, made in Python |
| [ovos-skill-egg-timer-example](https://github.com/emkay-voice/ovos-skill-egg-timer-example) | an egg timer that speaks when the eggs are done |
| [ovos-skill-good-morning-example](https://github.com/emkay-voice/ovos-skill-good-morning-example) | good morning at seven on weekdays, with a setting in the control panel |
| [ovos-skill-own-answers-example](https://github.com/emkay-voice/ovos-skill-own-answers-example) | your own answers to the house's questions |
| [ovos-skill-number-quiz-example](https://github.com/emkay-voice/ovos-skill-number-quiz-example) | a quiz that waits for the answer and counts the points |
| [ovos-skill-guess-the-number-example](https://github.com/emkay-voice/ovos-skill-guess-the-number-example) | guess the number – higher or lower, five guesses |
| [ovos-skill-did-you-mean-example](https://github.com/emkay-voice/ovos-skill-did-you-mean-example) | a fallback that suggests what you could say |
| [ovos-skill-music-example](https://github.com/emkay-voice/ovos-skill-music-example) | notes, drums and sounds on Emkay's synth, and the jam band |
| [ovos-skill-faces-example](https://github.com/emkay-voice/ovos-skill-faces-example) | a robot face, and pictures on the screen |
| [ovos-skill-own-radio-example](https://github.com/emkay-voice/ovos-skill-own-radio-example) | your own radio, with stations from SomaFM |
| [ovos-skill-bedtime-stories-example](https://github.com/emkay-voice/ovos-skill-bedtime-stories-example) | bedtime stories, read a sentence at a time – pause and continue |
| [ovos-skill-house-example](https://github.com/emkay-voice/ovos-skill-house-example) | the house: lights through Home Assistant, the weather outside, the doorbell |
| [ovos-skill-water-break-example](https://github.com/emkay-voice/ovos-skill-water-break-example) | a water break every 45 minutes on weekdays – with a notification when Emkay is behind other windows |

Written in Python, each in all of Emkay's languages – start from one in *Emkay: New skill*, or use it as a GitHub template:

| Repository | What it shows |
|---|---|
| [ovos-skill-hello-example](https://github.com/emkay-voice/ovos-skill-hello-example) | your first skill: say "hello from my skill" and it answers |
| [ovos-skill-quiz-example](https://github.com/emkay-voice/ovos-skill-quiz-example) | a quiz that keeps score – `get_response`, `ask_yesno` and stop |
| [ovos-skill-pictures-example](https://github.com/emkay-voice/ovos-skill-pictures-example) | pictures on the screen – "show me a dog" |
| [ovos-skill-air-quality-example](https://github.com/emkay-voice/ovos-skill-air-quality-example) | asking the web: air quality and UV where you are (Open-Meteo, no key) |
| [ovos-skill-answers-example](https://github.com/emkay-voice/ovos-skill-answers-example) | your own answers – a common query skill from a list of questions |
| [ovos-skill-radio-example](https://github.com/emkay-voice/ovos-skill-radio-example) | your own radio – stations played with the media player (OCP) |
| [ovos-skill-hints-example](https://github.com/emkay-voice/ovos-skill-hints-example) | a fallback skill that suggests the sentence you may have meant |
| [ovos-skill-common-reading-example](https://github.com/emkay-voice/ovos-skill-common-reading-example) | a reading provider: RSS and HTML scraping, caching, translation |
| [ovos-skill-adventure-example](https://github.com/emkay-voice/ovos-skill-adventure-example) | a little voice adventure made of blocks – the elves' workshop – played by the adventure engine |
| [ovos-skill-cloak-of-darkness-example](https://github.com/emkay-voice/ovos-skill-cloak-of-darkness-example) | the classic *Cloak of Darkness* made of blocks |
| [ovos-skill-home-example](https://github.com/emkay-voice/ovos-skill-home-example) | your own home automations with the home blocks – welcome home, good night, a humid bathroom |
| [ovos-phal-plugin-quiet-hours-example](https://github.com/emkay-voice/ovos-phal-plugin-quiet-hours-example) | a PHAL plugin: the voice down in the evening, up in the morning |

### OVOS plugins (made for Emkay, usable anywhere)

| Repository | What it is |
|---|---|
| [ovos-phal-plugin-browser](https://github.com/emkay-voice/ovos-phal-plugin-browser) | the browser tab as the device: volume, location, power, connectivity, sensors, camera |
| [ovos-audio-plugin-browser](https://github.com/emkay-voice/ovos-audio-plugin-browser) | the player for ovos-media: music, radio and podcasts in the browser's `<audio>` element, your own music from a folder too |
| [ovos-stt-plugin-whisper-browser](https://github.com/emkay-voice/ovos-stt-plugin-whisper-browser) | Whisper speech recognition on the device, in the browser – audio never leaves it |
| [ovos-stt-plugin-browser](https://github.com/emkay-voice/ovos-stt-plugin-browser) | the browser's own speech recognition (Web Speech API) |
| [ovos-tts-plugin-browser](https://github.com/emkay-voice/ovos-tts-plugin-browser) | the browser's own voices (Web Speech API, speechSynthesis) – for devices too small for Piper |
| [ovos-tts-plugin-piper-browser](https://github.com/emkay-voice/ovos-tts-plugin-piper-browser) | Piper voices made on the device, in the browser |
| [ovos-stt-plugin-wyoming](https://github.com/emkay-voice/ovos-stt-plugin-wyoming) | speech recognition from any Wyoming server, such as Home Assistant's Whisper (alpha) |
| [ovos-tts-plugin-wyoming](https://github.com/emkay-voice/ovos-tts-plugin-wyoming) | a voice from any Wyoming server, such as Home Assistant's Piper (alpha) |
| [ovos-assist-pipeline-plugin](https://github.com/emkay-voice/ovos-assist-pipeline-plugin) | intent pipeline: what Home Assistant's Assist recognizes (lights, heating, rooms) goes to Home Assistant |
| [ovos-phal-plugin-ha-link](https://github.com/emkay-voice/ovos-phal-plugin-ha-link) | links an OpenVoiceOS device to Home Assistant from the device's side – its bus and control panel, no open ports, works behind NAT |
| [ha-ovos-integration](https://github.com/emkay-voice/ha-ovos-integration) | the Home Assistant side: one integration for any OpenVoiceOS – each device with its control-panel settings, network log and Assist satellite; installed with HACS |
| [ovos-phal-plugin-midi](https://github.com/emkay-voice/ovos-phal-plugin-midi) | a MIDI instrument on the bus: a General MIDI synth skills play note by note, MIDI keyboards in, real instruments out |
| [ovos-ocp-tts-plugin](https://github.com/emkay-voice/ovos-ocp-tts-plugin) | text read aloud as media: `tts//` uris play as sentences in the device's own voice ([ovos-media#240](https://github.com/OpenVoiceOS/ovos-media/issues/240)) |
| [ovos-audio-transformer-plugin-autovolume](https://github.com/emkay-voice/ovos-audio-transformer-plugin-autovolume) | speaks up when the room is noisy and softly when it's quiet, and learns the volume you like – only loudness is measured |
| [ovos-audio-transformer-plugin-overheard-manners](https://github.com/emkay-voice/ovos-audio-transformer-plugin-overheard-manners) | gently comments on swearing it overhears – spotted on the device, nothing recorded or sent |
| [ovos-PHAL-plugin-sync](https://github.com/emkay-voice/ovos-PHAL-plugin-sync) | several devices that are one assistant: the skills' settings, language and place, and what skills remember, shared through a storage you choose and sealed with a key only your devices have – the page *My devices* in the control panel |
| [ovos-PHAL-plugin-peers](https://github.com/emkay-voice/ovos-PHAL-plugin-peers) | devices that each think for themselves but borrow from each other what they can't do – the home's lights, a MIDI keyboard – on the LAN only, no server (alpha) |
| [ovos-peer-persona-plugin](https://github.com/emkay-voice/ovos-peer-persona-plugin) | a persona another device lends through peers – the house's larger assistant – as one of your own |
| [ovos-media-provider-ha-music](https://github.com/emkay-voice/ovos-media-provider-ha-music) | Music Assistant through Home Assistant: "play Kim Larsen in the living room" – nothing to set up, it uses the link to Home Assistant the device already has |
| [ovos-PHAL-plugin-media-output](https://github.com/emkay-voice/ovos-PHAL-plugin-media-output) | the house's speakers, room by room – Chromecast, DLNA, Snapcast and Home Assistant media players behind one bus contract |
| [ovos-media-output-plugin-cast](https://github.com/emkay-voice/ovos-media-output-plugin-cast), [-snapcast](https://github.com/emkay-voice/ovos-media-output-plugin-snapcast), [-ha](https://github.com/emkay-voice/ovos-media-output-plugin-ha) | the speaker brands for it: Chromecast and DLNA, Snapcast groups, Home Assistant's media players |
| [ovos-PHAL-plugin-media-lender](https://github.com/emkay-voice/ovos-PHAL-plugin-media-lender) | a search of this device's media – NAS, radio, YouTube, SoundCloud – for other devices to play, lent with peers |
| [ovos-media-provider-peer](https://github.com/emkay-voice/ovos-media-provider-peer) | the house's media as this device's own OCP results, borrowed with peers and played here |
| [ovos-media-provider-my-radio](https://github.com/emkay-voice/ovos-media-provider-my-radio) | "play the radio" with no station named plays yours – the last one played, or the one you choose |
| [ovos-network-log](https://github.com/emkay-voice/ovos-network-log) | a network log for any OpenVoiceOS: every request – when, where, who asked, never what |
| [ovos-xray](https://github.com/emkay-voice/ovos-xray) | the x-ray for any OpenVoiceOS: how a sentence was understood, step by step – what it heard, which pipeline stages tried it and how sure each was, who answered, what left the device |
| [ovos-PHAL-plugin-network-scanner](https://github.com/emkay-voice/ovos-PHAL-plugin-network-scanner) | what is on the network, who is home and whether the internet works – mDNS and the neighbour table, the devices you choose followed by MAC, `ovos.presence.*` and `ovos.internet.*` on the bus; no root, nothing sent out |
| [ovos-PHAL-plugin-netpolicy](https://github.com/emkay-voice/ovos-PHAL-plugin-netpolicy) | per-service network policy – direct or blocked per service, and local only (first alpha) |
| [ovos-build-buddy-plugin-lego](https://github.com/emkay-voice/ovos-build-buddy-plugin-lego), [-ikea](https://github.com/emkay-voice/ovos-build-buddy-plugin-ikea) | building instructions for ovos-skill-build-buddy, from the makers' own sites (alpha) |
| [bricks-data](https://github.com/emkay-voice/bricks-data) | LEGO® set and part data from Rebrickable, rebuilt every week as small files a device fetches one at a time |
| [ovos-audio-transformer-plugin-noise-level](https://github.com/emkay-voice/ovos-audio-transformer-plugin-noise-level) | OpenVoiceOS audio transformer: how loud is it in the room, in decibels, and is it louder than it should be? Only loudness is measured, nothing recorded or sent |
| [ovos-PHAL-plugin-esphome](https://github.com/emkay-voice/ovos-PHAL-plugin-esphome) | OpenVoiceOS as an ESPHome device in Home Assistant: found by itself, no integration to install |
| [ovos-guide](https://github.com/emkay-voice/ovos-guide) | guides to the OVOS Universe – free books about OpenVoiceOS, for nerds, half-nerds and mini-nerds, with examples you can try in your browser. Drafts |
| [ovos-sentence](https://github.com/emkay-voice/ovos-sentence) | what was in a sentence? Takes it apart with OpenVoiceOS' own parsers – the wish, the numbers, the time and what was left over – and builds the answer in another language |
| [ovos-broadcast-guide](https://github.com/emkay-voice/ovos-broadcast-guide) | programme guides for OpenVoiceOS skills: read XMLTV, find what is on and when. Shared by the television and the radio skill |
| [ovos-media-output-plugin-kodi](https://github.com/emkay-voice/ovos-media-output-plugin-kodi) | kodi as one of the house's screens and speakers for OpenVoiceOS: films, streams and music on a Kodi in a room, found on the network. Made for Emkay Home, works on any OpenVoiceOS |
| [ovos-people-plugin](https://github.com/emkay-voice/ovos-people-plugin) | knows who is talking to OpenVoiceOS and how sure it is, for a device everybody shares |
| [ovos-radio-provider-camara](https://github.com/emkay-voice/ovos-radio-provider-camara) | rádio Câmara (Brazil's Chamber of Deputies) for ovos-skill-radio, with its week of programmes. Off until you have read its terms and turn it on |
| [ovos-radio-provider-dr](https://github.com/emkay-voice/ovos-radio-provider-dr) | danmarks Radio for ovos-skill-radio: P1 to P8 with their programmes. Off until you have read DR's terms and turn it on. Not made by DR |
| [ovos-radio-provider-ebc](https://github.com/emkay-voice/ovos-radio-provider-ebc) | rádio MEC and Rádio Nacional (EBC, Brazil) for ovos-skill-radio, with a week of programmes. Off until you have read its terms and turn it on |
| [ovos-radio-provider-freeview](https://github.com/emkay-voice/ovos-radio-provider-freeview) | freeview-EPG for ovos-skill-radio: programmes for the British and Irish radio stations you add. Off until you have read its terms and turn it on |
| [ovos-radio-provider-fro](https://github.com/emkay-voice/ovos-radio-provider-fro) | radio FRO (Linz, Austria) for ovos-skill-radio, with its programmes about a week ahead. Off until you have read its terms and turn it on |
| [ovos-radio-provider-kexp](https://github.com/emkay-voice/ovos-radio-provider-kexp) | KEXP Seattle for ovos-skill-radio: the station with its shows and hosts, a week ahead. Off until you have read its terms and turn it on |
| [ovos-radio-provider-rnz](https://github.com/emkay-voice/ovos-radio-provider-rnz) | RNZ for ovos-skill-radio: RNZ National and RNZ Concert with a week of programmes. Off until you have read its terms and turn it on |
| [ovos-tv-provider-archive](https://github.com/emkay-voice/ovos-tv-provider-archive) | old television for ovos-skill-tv, from the Internet Archive: cartoons, space, trains, silent comedy and the first films ever made |
| [ovos-tv-provider-dk-regions](https://github.com/emkay-voice/ovos-tv-provider-dk-regions) | danish regional television, live, for ovos-skill-tv: TV 2 Fyn, TV2 Bornholm, TV 2 Kosmopol, tvSyd and TV2 Østjylland. Off until you have read the terms and turn it on |
| [ovos-tv-provider-dr](https://github.com/emkay-voice/ovos-tv-provider-dr) | DR1, DR2 and DR Ramasjang, live and in Denmark, for ovos-skill-tv. Off until you have read DR's terms and turn it on. Not made by DR |
| [ovos-tv-provider-peertube](https://github.com/emkay-voice/ovos-tv-provider-peertube) | follow channels and playlists on any PeerTube server as television channels, for ovos-skill-tv, in the server's own player |
| [ovos-tv-provider-public](https://github.com/emkay-voice/ovos-tv-provider-public) | the United Nations' and the European Union's own television, for ovos-skill-tv |
| [ovos-tv-provider-twitch](https://github.com/emkay-voice/ovos-tv-provider-twitch) | follow Twitch channels as television channels, live, for ovos-skill-tv, in Twitch's own player. Off until you have read Twitch's conditions and turn it on |
| [ovos-tv-provider-youtube](https://github.com/emkay-voice/ovos-tv-provider-youtube) | follow YouTube channels as television channels, for ovos-skill-tv: the newest videos one after the other, in YouTube's own player |
| [ovos-video-plugin-browser](https://github.com/emkay-voice/ovos-video-plugin-browser) | OpenVoiceOS video player: shows videos on the screen in a browser, and stations' own players that are web pages, for ovos-media |
| [ovos-media-provider-radio](https://github.com/emkay-voice/ovos-media-provider-radio) | "Play P1": radio stations by their name, for OpenVoiceOS' media player. The stations come from small providers, one for each source, and from you |
| [ovos-media-provider-tv](https://github.com/emkay-voice/ovos-media-provider-tv) | "Play France 24": television channels and films by their name, for OpenVoiceOS' media player. The channels come from small providers, one for each source, and from you. Made for Emkay, works on any OpenVoiceOS with a screen |
| [ovos-radio-provider-abc](https://github.com/emkay-voice/ovos-radio-provider-abc) | ABC, Australia's public radio, for ovos-skill-radio: Radio National, triple j, Classic, NewsRadio and the local stations with their programmes, and recordings. Off until you have read its terms and turn it on |
| [ovos-radio-provider-err](https://github.com/emkay-voice/ovos-radio-provider-err) | ERR, Estonia's public radio, for ovos-skill-radio: Vikerraadio, Raadio 2, Klassikaraadio, Raadio 4 and Raadio Tallinn with their programmes, and recordings. Off until you have read its terms and turn it on |
| [ovos-radio-provider-freie-radios](https://github.com/emkay-voice/ovos-radio-provider-freie-radios) | free radios in Austria for ovos-skill-radio: AGORA and CR 94.4 with their programmes, and recordings. Off until you have read about it and turn it on |
| [ovos-radio-provider-romania](https://github.com/emkay-voice/ovos-radio-provider-romania) | radio România, Romania's public radio, for ovos-media-provider-radio: Actualități with its programmes, Cultural, Muzical, Antena Satelor and more. Off until you have read its terms and turn it on |
| [ovos-radio-provider-rtbf](https://github.com/emkay-voice/ovos-radio-provider-rtbf) | RTBF, Belgium's French-language public radio, for ovos-skill-radio: La Première, VivaCité, Musiq3, Classic 21 and Tipik with their programmes. Off until you have read its terms and turn it on |
| [ovos-radio-provider-rts](https://github.com/emkay-voice/ovos-radio-provider-rts) | RTS, French-speaking Switzerland's public radio, for ovos-skill-radio: RTS Première, Espace 2, Couleur 3 and Option Musique with today's programmes. Off until you have read its terms and turn it on |
| [ovos-radio-provider-vatican](https://github.com/emkay-voice/ovos-radio-provider-vatican) | vatican Radio in fourteen languages, for ovos-media-provider-radio, with its programmes. Off until you have read its terms and turn it on |
| [ovos-tv-provider-ebc](https://github.com/emkay-voice/ovos-tv-provider-ebc) | TV Brasil, Canal Gov and Canal Educação, live, for ovos-media-provider-tv. Off until you have read EBC's terms and turn it on. Not made by EBC |
| [ovos-tv-provider-parliaments](https://github.com/emkay-voice/ovos-tv-provider-parliaments) | the television of eight parliaments, live, for ovos-media-provider-tv. Off until you have read their terms and turn it on |
| [ovos-tv-provider-voa](https://github.com/emkay-voice/ovos-tv-provider-voa) | voice of America's television, live, for ovos-media-provider-tv. Says who is behind it, and is off until you have read that and turn it on. Not made by VOA |

### OVOS skills

| Repository | What it is |
|---|---|
| [ovos-skill-about-emkay](https://github.com/emkay-voice/ovos-skill-about-emkay) | who Emkay is and where it comes from – Mycroft's Mark 1 and Mark 2, OpenVoiceOS |
| [ovos-skill-guardian](https://github.com/emkay-voice/ovos-skill-guardian) | your privacy by voice: what went out today, who hears you, going offline |
| [ovos-skill-store](https://github.com/emkay-voice/ovos-skill-store) | find and install skills by voice, from one or more skill stores |
| [ovos-skill-kiosk](https://github.com/emkay-voice/ovos-skill-kiosk) | full screen, screen kept on and install as an app, by voice |
| [ovos-skill-autovolume](https://github.com/emkay-voice/ovos-skill-autovolume) | auto volume by voice: on and off, how it stands, forget what it has learned |
| [ovos-skill-wikidata](https://github.com/emkay-voice/ovos-skill-wikidata) | short, current facts from Wikidata – who leads a country, capitals, population, birthdays, where places are; no keys |
| [ovos-skill-wiki-offline](https://github.com/emkay-voice/ovos-skill-wiki-offline) | fully offline general knowledge: Wikipedia's ~10,000 vital articles |
| [ovos-skill-fallback-learn](https://github.com/emkay-voice/ovos-skill-fallback-learn) | teach the assistant answers: it asks about what it couldn't answer and remembers what you tell it – on all your devices |
| [ovos-skill-prospector](https://github.com/emkay-voice/ovos-skill-prospector) | OpenVoiceOS' whole ecosystem by voice: which skill would take a sentence, which OVOS channel you're on, how a skill is doing, what's new (alpha) |
| [ovos-skill-when](https://github.com/emkay-voice/ovos-skill-when) | say it now, have it done when you want: anything you can ask, at 7, every weekday or when something happens – "when the front door opens, turn on the light" – and hear what's planned (alpha) |
| [ovos-skill-geography](https://github.com/emkay-voice/ovos-skill-geography) | capitals, continents, borders, area, currency and languages of the 194 UN member states – fully offline, with the country on a map |
| [ovos-skill-geometry](https://github.com/emkay-voice/ovos-skill-geometry) | shapes and terms, formulas and Pythagoras, recited and worked out – with the figure on the screen |
| [ovos-skill-calculator](https://github.com/emkay-voice/ovos-skill-calculator) | a calculator: arithmetic, percentages, squares and roots – fully offline |
| [ovos-skill-convert](https://github.com/emkay-voice/ovos-skill-convert) | a unit converter: length, weight, volume, temperature, speed and more – fully offline |
| [ovos-skill-karaoke](https://github.com/emkay-voice/ovos-skill-karaoke) | the device sings – its own voice autotuned onto the melody, with a band – or plays karaoke, with words and chords on the screen |
| [ovos-skill-jamband](https://github.com/emkay-voice/ovos-skill-jamband) | a band you lead with your voice: drums, then bass, then the whole band, in any style and key |
| [ovos-skill-music-teacher](https://github.com/emkay-voice/ovos-skill-music-teacher) | piano, guitar and bass lessons: it shows you, plays it, listens to you play and tells you what was right; a tuner, and a course per instrument |
| [ovos-skill-my-devices](https://github.com/emkay-voice/ovos-skill-my-devices) | your other devices by voice: "sync with my other devices", "when did you last sync?", "which devices are you together with?" |
| [ovos-skill-network-scanner](https://github.com/emkay-voice/ovos-skill-network-scanner) | who is home, is the internet down (router or provider), is the printer on the network – and said out loud when it happens |
| [ovos-skill-intercom](https://github.com/emkay-voice/ovos-skill-intercom) | spoken messages to another OVOS device in the house, with a spoken reply |
| [ovos-skill-hygge](https://github.com/emkay-voice/ovos-skill-hygge) | something cosy on the screen when nothing else is going on – xfishtank's fish, a candle, the advent wreath, snow, northern lights – stepping aside the moment you speak |
| [ovos-skill-photo-frame](https://github.com/emkay-voice/ovos-skill-photo-frame) | your own pictures on the screen, one at a time, fading gently into the next – when it's quiet, or when you ask |
| [ovos-skill-day-plan](https://github.com/emkay-voice/ovos-skill-day-plan) | the day's routines on the screen, one step at a time: pictures, "done" for each step, a countdown before a change, breaks and feelings in words |
| [ovos-skill-recipe-helper](https://github.com/emkay-voice/ovos-skill-recipe-helper) | offline recipes from the Wikibooks cookbooks, read aloud and shown on the screen – the Cooking Teacher cooks from them |
| [ovos-skill-bricks](https://github.com/emkay-voice/ovos-skill-bricks) | find LEGO® bricks by voice: what a part is, which sets have it, the number to order it by, a brick list – and "what can I build?" from the sets you have (alpha) |
| [ovos-skill-build-buddy](https://github.com/emkay-voice/ovos-skill-build-buddy) | turns the pages of picture instructions by voice while your hands are busy, and remembers where you got to – LEGO® and IKEA are plugins (alpha) |
| [ovos-skill-nato-alphabet](https://github.com/emkay-voice/ovos-skill-nato-alphabet) | spells words with the NATO alphabet – Alpha, Bravo, Charlie… |
| [ovos-skill-morse-code](https://github.com/emkay-voice/ovos-skill-morse-code) | text to and from Morse code, played as beeps |
| [ovos-skill-inside-voice](https://github.com/emkay-voice/ovos-skill-inside-voice) | how loud are we? Ask how many decibels it is, or let it keep an eye on the noise - in a class, or at home in the evening - and say kindly when we should keep it down a little |
| [ovos-skill-my-music](https://github.com/emkay-voice/ovos-skill-my-music) | "Play some music" plays music you like: your styles and artists, and else more of what was played last. For Emkay and any OpenVoiceOS |
| [ovos-skill-kitchen-basics](https://github.com/emkay-voice/ovos-skill-kitchen-basics) | the plain, everyday recipes, what goes in them, and what to use instead when something is missing |
| [ovos-skill-radio](https://github.com/emkay-voice/ovos-skill-radio) | a radio guide you can ask: what is on, when and on which station, and hear it |
| [ovos-skill-tv](https://github.com/emkay-voice/ovos-skill-tv) | a television for channels from providers you install or add yourself, and a TV guide you can ask |
| [ovos-skill-emkay-out-loud](https://github.com/emkay-voice/ovos-skill-emkay-out-loud) | reads Emkay Out Loud, the magazine about Emkay, aloud and shows its pictures |
| [ovos-skill-funny-faces](https://github.com/emkay-voice/ovos-skill-funny-faces) | the face on the screen shows its faces, one at a time, with a dry remark for each, and a game of guessing them |
| [ovos-skill-shopkeeper](https://github.com/emkay-voice/ovos-skill-shopkeeper) | order at a drive-in by talking, as with a person - a demo of a whole conversation in OpenVoiceOS, with pictures |

### Teachers

Patient teachers by voice, all built the same way on one shared library: I show you, we do one
together, you practise – with homework help and answers to questions in the pipeline. All in the store
or coming very soon, none reviewed by people who know the field yet ([the manual's chapter](https://emkay.ai/manual/12-learning.html)). Most have a guide for teachers
and parents in `docs/guide`, also as a PDF.

| Repository | What it is |
|---|---|
| [ovos-skill-math-teacher](https://github.com/emkay-voice/ovos-skill-math-teacher) | maths from counting in pre-school to equations in grade 9 – over 50 topics in levels, written on the screen as by hand, homework help with the child's own problem, and a guide for teachers and parents |
| [ovos-skill-reading-teacher](https://github.com/emkay-voice/ovos-skill-reading-teacher) | learning to read and spell: sound games with no screen – rhymes, syllables, sounds, blending – then letters, reading aloud, dictation and spelling rules |
| [ovos-skill-language-teacher](https://github.com/emkay-voice/ovos-skill-language-teacher) | this week's words heard both ways, a basic course, pronunciation and spelling, and an offline dictionary – any Emkay language |
| [ovos-skill-ai-teacher](https://github.com/emkay-voice/ovos-skill-ai-teacher) | how AI works, privacy online and checking sources – with the assistant itself as the textbook, live through Emkay's x-ray |
| [ovos-skill-code-teacher](https://github.com/emkay-voice/ovos-skill-code-teacher) | programming by voice – loops, if, variables, functions, reading Python – answering "what is a loop?" and opening the lesson in Emkay Blocks |
| [ovos-skill-copyright-teacher](https://github.com/emkay-voice/ovos-skill-copyright-teacher) | copyright, licences and free software: "may I use it?", public domain, Creative Commons, gratis vs. free, copyleft – always saying where the answer applies |
| [ovos-skill-religion-teacher](https://github.com/emkay-voice/ovos-skill-religion-teacher) | religions and worldviews side by side – festivals, symbols, buildings, the same story in three religions; describing, never preaching (not reviewed yet) |
| [ovos-skill-cooking-teacher](https://github.com/emkay-voice/ovos-skill-cooking-teacher) | safe in the kitchen, clean hands, the food groups, measuring – and a recipe from the recipe helper cooked together, step by step; nutrition from the national food table nearest your language (not reviewed yet) |
| [ovos-skill-science-teacher](https://github.com/emkay-voice/ovos-skill-science-teacher) | physics and chemistry worked out together – Ohm's law with the circuit on the board, weight on other worlds, the periodic table, float or sink, pH, temperature, energy and pressure – and experiments at home with things from the kitchen (not reviewed yet) |
| [ovos-skill-space-teacher](https://github.com/emkay-voice/ovos-skill-space-teacher) | the sky where you are – what you can see tonight, the Sun, the Moon's phase, the planets, shooting stars and eclipses, worked out on the device (not reviewed yet) |
| [ovos-skill-health-teacher](https://github.com/emkay-voice/ovos-skill-health-teacher) | hygiene, germs, illness and medicine – a hand washing buddy, coughing into your sleeve, vaccines; never doses or diagnoses, always where to call (not reviewed yet) |
| [ovos-skill-tooth-teacher](https://github.com/emkay-voice/ovos-skill-tooth-teacher) | a brushing buddy – two minutes with music and a mouth that lights up where to brush – and talks about teeth, bacteria and sugar (not reviewed yet) |
| [ovos-skill-brain-teacher](https://github.com/emkay-voice/ovos-skill-brain-teacher) | *Me and my brain* – sleep, feelings, all brains are different, and autism and ADHD at a child's level, with parts for parents and adults (not reviewed yet) |
| [ovos-skill-rights-teacher](https://github.com/emkay-voice/ovos-skill-rights-teacher) | children's rights for children: my body is mine, good and bad secrets, safe grown-ups, the UN Convention – and for grown-ups (not reviewed yet) |
| [ovos-skill-body-teacher](https://github.com/emkay-voice/ovos-skill-body-teacher) | the body, boundaries and families, as in school – off until a grown-up in the home turns it on (a draft, not reviewed yet) |
| [blocks – Learn to code](https://github.com/emkay-voice/blocks/blob/main/learn/README.md) | the Code Teacher's lessons: program the assistant itself, lesson by lesson in Emkay Blocks, then in Python in Emkay Code – Emkay checks your solution by talking to it |
| [ovos-teacher-core](https://github.com/emkay-voice/ovos-teacher-core) | the shared library behind the teachers: lessons and talks, levels and curriculum maps, learners, the board, the progress report and the staff room, the safety layer and calm mode – a new teacher is engines plus content |
| [ovos-patient-listening](https://github.com/emkay-voice/ovos-patient-listening) | hear a late answer without the wake word, the OVOS way – for teachers, board games and quizzes |
| [ovos-teacher-data-wiktionary](https://github.com/emkay-voice/ovos-teacher-data-wiktionary), [-tatoeba](https://github.com/emkay-voice/ovos-teacher-data-tatoeba), [-pictures](https://github.com/emkay-voice/ovos-teacher-data-pictures) | offline data for the teachers, each with its own licence: words, example sentences and pictures |
| [ovos-teacher-data-food-dk](https://github.com/emkay-voice/ovos-teacher-data-food-dk), [-se](https://github.com/emkay-voice/ovos-teacher-data-food-se), [-no](https://github.com/emkay-voice/ovos-teacher-data-food-no), [-gb](https://github.com/emkay-voice/ovos-teacher-data-food-gb), [-fr](https://github.com/emkay-voice/ovos-teacher-data-food-fr) | the national food tables for the Cooking Teacher – Frida, Livsmedelsverket, Matvaretabellen, CoFID and Ciqual – each with its own licence and licence notes |

### Learn and practice

Emkay as a coach: it talks you through it, shows it on the screen and – where it fits – plays along. And the practice skills: quizzes rather than teachers.

| Repository | What it is |
|---|---|
| [ovos-skill-exercise-coach](https://github.com/emkay-voice/ovos-skill-exercise-coach) | guided exercises at home with moving pictures – chair exercises, an exercise band, balance and calm breathing, with the jam band playing along |
| [ovos-skill-dance-teacher](https://github.com/emkay-voice/ovos-skill-dance-teacher) | learn to dance at home: footprints that light up on the beat, a dancing figure, dance counts – waltz, cha-cha, swing, line dance, lanciers |
| [ovos-skill-math-practice](https://github.com/emkay-voice/ovos-skill-math-practice) | counting, times tables and arithmetic quizzes, written on a board with dots to count |
| [ovos-skill-geography-practice](https://github.com/emkay-voice/ovos-skill-geography-practice) | capitals, continents and borders – quizzes and lessons with maps and flags, and a map and a flag quiz |
| [ovos-skill-geometry-practice](https://github.com/emkay-voice/ovos-skill-geometry-practice) | shapes, area, perimeter and Pythagoras – quizzes and lessons with the figures on the screen |
| [ovos-skill-science-practice](https://github.com/emkay-voice/ovos-skill-science-practice) | science by voice – the periodic table, the planets, physical constants, atoms, electricity, density, sound, motion, energy and temperature: ask a fact, let Emkay teach you, then a quiz on just that; offline, in all of Emkay's languages |
| [ovos-skill-trivia-quiz](https://github.com/emkay-voice/ovos-skill-trivia-quiz) | a general-knowledge game – ten questions about art, books, music, geography, nature, everyday things and Emkay itself, three options each; offline, in all of Emkay's languages |
| [ovos-skill-cooking-practice](https://github.com/emkay-voice/ovos-skill-cooking-practice) | practise everyday food knowledge: what goes in the plain dishes, what yeast does, and what replaces what |

### Games and adventures

Games you play by voice, with pictures on the screen and the jam band playing along – on a phone
standing up as well as on a screen lying down. While a game is on, what you say goes to the game
first, and *stop* saves it.

| Repository | What it is |
|---|---|
| [ovos-skill-adventure](https://github.com/emkay-voice/ovos-skill-adventure) | the adventure engine: explore, pick things up and solve puzzles by voice; the adventures are plugins, or made in Emkay Blocks |
| [ovos-adventure-plugin-emkay-in-space](https://github.com/emkay-voice/ovos-adventure-plugin-emkay-in-space) | *Emkay in Space* – you wake up alone on a spaceship whose computer does not want you to leave: find Emkay, find a way out |
| [ovos-adventure-plugin-emkays-quest](https://github.com/emkay-voice/ovos-adventure-plugin-emkays-quest) | *Emkay's Quest* – the big one: a fairytale land where the stories are getting mixed up |
| [ovos-adventure-plugin-sunken-ship](https://github.com/emkay-voice/ovos-adventure-plugin-sunken-ship) | *The Sunken Ship* – Åke Forslund's Underwater Adventure from the Mycroft days, reworked |
| [ovos-adventure-plugin-night-watch](https://github.com/emkay-voice/ovos-adventure-plugin-night-watch) | *The Night Watch* – a museum where the exhibits wake up at midnight |
| [ovos-adventure-plugin-dragons-egg](https://github.com/emkay-voice/ovos-adventure-plugin-dragons-egg), [-egg-hunt](https://github.com/emkay-voice/ovos-adventure-plugin-egg-hunt), [-hatchery](https://github.com/emkay-voice/ovos-adventure-plugin-hatchery) | three adventures with the OVOS egg |
| [ovos-adventure-plugin-cloak-of-darkness](https://github.com/emkay-voice/ovos-adventure-plugin-cloak-of-darkness), [-colossal-cave](https://github.com/emkay-voice/ovos-adventure-plugin-colossal-cave) | two classics: *Cloak of Darkness* and *Colossal Cave* |
| [ovos-skill-pixman](https://github.com/emkay-voice/ovos-skill-pixman) | a maze game, turn by turn: you say *left*, Pixman walks and eats the golden dots, then the ghosts take their steps |
| [ovos-skill-star-patrol](https://github.com/emkay-voice/ovos-skill-star-patrol) | the 1971 space game by voice: command the starship Emkay against the Krakons – *shields 500*, *torpedo course 3* |
| [ovos-skill-worm](https://github.com/emkay-voice/ovos-skill-worm) | *The Worm*: steer a hungry worm to the apples – up, down, left, right – and it keeps on crawling |
| [ovos-skill-light-trails](https://github.com/emkay-voice/ovos-skill-light-trails) | *Light Trails*: a light-bike game – turn left and right in time, against one to three bots |
| [ovos-skill-drawing](https://github.com/emkay-voice/ovos-skill-drawing) | draw and guess: Emkay draws a line at a time and you guess – *no*, *nope*, *close!* – over 200 drawings; and a drawing teacher that draws one part at a time while you draw along |
| [ovos-skill-knockknock](https://github.com/emkay-voice/ovos-skill-knockknock) | knock knock and other jokes, told as a game – and teach it your own: it tells them on with who taught it (*"this one's from Sofie!"*); offline |
| [ovos-skill-code-breaker](https://github.com/emkay-voice/ovos-skill-code-breaker) | crack Emkay's secret colour code by voice, or let Emkay crack yours |
| [ovos-skill-ludo](https://github.com/emkay-voice/ovos-skill-ludo) | Ludo on your own board: say your moves, Emkay keeps the board and the rules and can join as a player |
| [ovos-skill-kalaha](https://github.com/emkay-voice/ovos-skill-kalaha) | Kalaha on your own board: Emkay shows where the stones go and plays the other side |
| [ovos-skill-yatzy](https://github.com/emkay-voice/ovos-skill-yatzy) | Yatzy with your own dice or Emkay's |
| [ovos-skill-chess](https://github.com/emkay-voice/ovos-skill-chess) | chess against Emkay, with its own engine |
| [ovos-skill-checkers](https://github.com/emkay-voice/ovos-skill-checkers), [-mill](https://github.com/emkay-voice/ovos-skill-mill), [-reversi](https://github.com/emkay-voice/ovos-skill-reversi), [-four-in-a-row](https://github.com/emkay-voice/ovos-skill-four-in-a-row), [-backgammon](https://github.com/emkay-voice/ovos-skill-backgammon), [-snakes-and-ladders](https://github.com/emkay-voice/ovos-skill-snakes-and-ladders) | more board games against or with Emkay: checkers, Nine Men's Morris, reversi, four in a row, backgammon, snakes and ladders |

### Stories and reading

Providers for the [common reading pipeline](https://github.com/OpenVoiceOS/ovos-common-reading-pipeline-plugin): "read me a fairy tale" and so on.

| Repository | What it reads |
|---|---|
| [ovos-skill-andersen-tales](https://github.com/emkay-voice/ovos-skill-andersen-tales) | Hans Christian Andersen's fairy tales |
| [ovos-skill-grimm-tales](https://github.com/emkay-voice/ovos-skill-grimm-tales) | the Brothers Grimm's fairy tales |
| [ovos-skill-andrew-lang-tales](https://github.com/emkay-voice/ovos-skill-andrew-lang-tales) | Andrew Lang's Fairy Books |
| [ovos-skill-1001-nights](https://github.com/emkay-voice/ovos-skill-1001-nights) | tales from the Thousand and One Nights – Ali Baba, Aladdin, Sindbad – from Wikisource |
| [ovos-skill-bechstein-tales](https://github.com/emkay-voice/ovos-skill-bechstein-tales) | Ludwig Bechstein's German fairy tales (German) |
| [ovos-skill-cosquin-tales](https://github.com/emkay-voice/ovos-skill-cosquin-tales) | Emmanuel Cosquin's Lorraine folk tales (French) |
| [ovos-skill-molbo](https://github.com/emkay-voice/ovos-skill-molbo) | the Danish Molbo stories about the wise people of Mols, retold from 1862 and told in every Emkay language; a common reading provider; offline |
| [ovos-skill-365tomorrows-stories](https://github.com/emkay-voice/ovos-skill-365tomorrows-stories) | daily flash sci-fi from 365tomorrows.com |
| [ovos-skill-voices-of-tomorrow](https://github.com/emkay-voice/ovos-skill-voices-of-tomorrow) | 365tomorrows' *Voices of Tomorrow* audio readings (a media skill) |
| [ovos-skill-arxiv-papers](https://github.com/emkay-voice/ovos-skill-arxiv-papers) | arXiv paper abstracts |
| [ovos-skill-horoscope-readings](https://github.com/emkay-voice/ovos-skill-horoscope-readings) | the daily horoscope, in any language |
| [ovos-skill-opds-books](https://github.com/emkay-voice/ovos-skill-opds-books) | books from e-book catalogs (OPDS, Standard Ebooks) |
| [ovos-skill-documents](https://github.com/emkay-voice/ovos-skill-documents) | your own documents – text, Markdown, PDF, Word, OpenDocument, EPUB and HTML – from folders or urls |

### Models and training

| Repository | What it is |
|---|---|
| [stt-models](https://github.com/emkay-voice/stt-models) | speech recognition models per language, converted to ONNX for the browser – and why each language uses its model (e.g. a national Danish model) |
| [hey-emkay-wakeword](https://github.com/emkay-voice/hey-emkay-wakeword) | training "hey M K", Emkay's own wake word (openWakeWord, Colab notebook) |

Converted models are published on Hugging Face: [Emkay-Voice](https://huggingface.co/Emkay-Voice).

### Hardware

| Repository | What it is |
|---|---|
| [emkay-bootable](https://github.com/emkay-voice/emkay-bootable) | Emkay on the device itself: an image for a Mycroft Mark II (its microphones, speaker, screen, buttons and light ring) and one for a Raspberry Pi 4 or 5 – everything in the image, Wi-Fi set up from a phone by QR code (early alpha, [the manual's chapter](https://emkay.ai/manual/18-on-a-device.html)) |
| [emkay-reference](https://github.com/emkay-voice/emkay-reference) | off-the-shelf hardware for Emkay and Emkay Home – what to buy, how to put it together, and how a maker can make it their own ([emkay.ai/makers](https://emkay.ai/makers/), concept) |
| [emkay-kiosk](https://github.com/emkay-voice/emkay-kiosk) | guides and scripts to give Emkay a fixed screen of its own – iPhone/iPad, Android, Windows, Linux and Raspberry Pi in kiosk mode |
| [emkay-capsule](https://github.com/emkay-voice/emkay-capsule) | a 3D-printable shell that stands a phone upright as an Emkay speaker, inspired by the 2018 Mark II Kickstarter concept (concept stage) |
| [emkay-brick](https://github.com/emkay-voice/emkay-brick) | an Emkay you build from LEGO® bricks: the model, part numbers and step-by-step instructions, for a Raspberry Pi with a 5″ screen or an old phone (concept, not built with real bricks yet) |

## Thanks

Emkay stands on the shoulders of [Mycroft AI](https://mycroft.ai) and the
[OpenVoiceOS](https://openvoiceos.org) community. It is a community project under Apache-2.0 –
issues, ideas and pull requests are welcome in any of the repositories above. Questions, ideas and
what you made go in [Discussions](https://github.com/orgs/emkay-voice/discussions) – reading needs no account.
