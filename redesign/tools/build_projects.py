"""Build redesign/work/<slug>/index.html project pages from the Burnside Bridge layout."""
import html, json, os, sys

ROOT = sys.argv[1]  # path to redesign/
T = lambda s: f'<span class="todo">[{s}]</span>'
IMG = "../../../assets/images/"
def W(mid, w=1600):
    """Hotlinked image from hungrymantis.com's Wix media (mockup only; copy locally before launch)."""
    return f"https://static.wixstatic.com/media/{mid}/v1/fill/w_{w},h_{w*9//16},al_c,q_85,enc_auto/{mid.split('~')[0]}.jpg"
def SRC(x):
    return x if x.startswith("http") else IMG + x

SERVICES = {
    "filming": ("filming/", "Filming &amp; Drone"),
    "post": ("post-production/", "Post-Production &amp; VFX"),
    "apps": ("vr-apps/", "VR Apps &amp; Virtual Tours"),
    "events": ("events/", "Events"),
}

P = [
    dict(slug="burnside-bridge", title="Earthquake Ready Burnside Bridge",
         thumb="ProjectThumbnails/FilmingAndVFX.jpg", tags=["360° Filming", "Drone", "VFX"]),  # hand-written page, only used for "next" links
    dict(
        slug="break-to-build", title="Break to Build", crumb="XR Filming, Dome &amp; Editing",
        seo_title="Break to Build: Site-Specific Dance in VR and Fulldome",
        desc="Break to Build, an evolving XR production with choreographer Laura Cannon at the Zidell property in Portland: VR180/360, drone, underwater and dome films by Forrest Brennan.",
        lede="An evolving XR production exploring the Zidell property in SW Portland through the eyes of Laura Cannon, a choreographer who specializes in site-specific dance. This screener is cut for the dome.",
        yt="iNfvSZTreCI", thumb="ProjectThumbnails/DomeFilmingAndEditing.jpg", alt="Break to Build dome screener",
        tags=["Dome Filming", "Editing"],
        facts=[("Client", '<a href="https://prolabdance.com/" target="_blank" rel="noopener">Laura Cannon / ProLab Dance</a>'), ("Role", "Filming, Editing, Live XR, Distribution"), ("Format", "Dome, VR and live shows"), ("Year", T("year")), ("Tools", "VR180, 360°, drone, photogrammetry")],
        brief="<p>Laura Cannon is creating a series of films around the Zidell property, a former shipyard site in SW Portland. Her ideas are often things no one has tried before, so the only way to find out if they work is to build and test them.</p>",
        did=[("Filming with every tool available", "VR180 and 360° cameras, photogrammetry, drones, underwater housings, cable cams, gimbals, green screen, spatial audio and camera rigs on skateboards."),
             ("Editing and distribution", "every piece of footage is converted for dome projection, live shows and XR experiences."),
             ("Live XR assistance", "running the immersive side of the performances.")],
        result=f"<p>{T('Where the dome screener has played, and what is next for the project.')}</p>",
        stills=[W("633af0_8f0d5c4d98334e0dbfa85c1b3a042fdf~mv2.jpg"), W("633af0_7d65b260205542d4a3d84097d706484d~mv2.jpg", 900), None],
        services=["filming", "post"], cta="Making something for a planetarium or dome?",
    ),
    dict(
        slug="for-the-trees", title="For The Trees", crumb="VFX &amp; Compositing",
        seo_title="For The Trees: VFX &amp; Compositing",
        desc="Visual effects and compositing by Forrest Brennan for For The Trees, made with Oregon Forests Forever.",
        lede=f"Visual effects and compositing for For The Trees. {T('One sentence on what the film is and what the VFX had to do.')}",
        yt="0D69Ni2XPv0", start=935, thumb="ProjectThumbnails/VFX.jpg", alt="Visual effects still from For The Trees",
        tags=["VFX", "Compositing"],
        facts=[("Client", "Oregon Forests Forever"), ("Role", "VFX, Compositing"), ("Format", T("format")), ("Year", T("year")), ("Tools", f"Resolve Fusion, {T('other software')}")],
        brief=f"<p>{T('What the film is about, and which shots needed effects.')}</p>",
        did=[("VFX compositing", f"{T('What was added, removed or replaced in the shots')}"),
             ("Finishing", f"{T('Colour, clean-up, delivery format')}")],
        result=f"<p>{T('Where it was shown and how it was used.')}</p>",
        note="The video starts at the VFX section (15:35).",
        stills=[None, None, None],
        services=["post"], cta="Need effects that hold up on the big screen?",
    ),
    dict(
        slug="nasa-jpl", title="Immersive Space Exploration", crumb="360° Filming",
        seo_title="NASA JPL: Immersive Space Exploration in 360°",
        desc="360° filming at NASA's Jet Propulsion Laboratory for an immersive space exploration experience, by Forrest Brennan.",
        lede=f"360° filming at NASA's Jet Propulsion Laboratory for an immersive space exploration experience. {T('One sentence on who it was for and what viewers get to see.')}",
        yt=None, thumb="ImmersiveFilming/NASA.jpg", alt="360° camera at NASA Jet Propulsion Laboratory",
        tags=["360° Filming"],
        facts=[("Client", "NASA Jet Propulsion Laboratory"), ("Role", "360° Filming"), ("Format", f"360° video, {T('resolution')}"), ("Year", T("year")), ("Tools", T("camera"))],
        brief=f"<p>{T('What JPL wanted people to experience, and where it was shown (headsets, web, events like Girls in Space Day?).')}</p>",
        did=[("360° capture", f"inside JPL facilities. {T('Which locations, camera, any access or safety limits')}"),
             ("Post-production", f"{T('Stitching, editing, delivery, if you did it')}")],
        result=f"<p>{T('Where it was shown and the response.')}</p>",
        stills=[None, None, None],
        services=["filming", "events"], cta="Want people to stand somewhere they never could?",
    ),
    dict(
        slug="sxsw-new-mexico-house", title="New Mexico House at SXSW 2026", crumb="Live Event Filming &amp; Editing",
        seo_title="New Mexico House at SXSW 2026: Multi-cam Event Video",
        desc="Multi-camera filming and editing of New Mexico House at SXSW 2026 by Forrest Brennan.",
        lede=f"Multi-camera coverage of New Mexico House at SXSW 2026, cut between angles for a finished event film. {T('One sentence on the event.')}",
        yt="Vihid9aXh1k", thumb="ProjectThumbnails/LiveEvents.jpg", alt="New Mexico House at SXSW 2026",
        tags=["Multi-cam Filming", "Editing"],
        facts=[("Client", "New Mexico House"), ("Role", "Multi-cam Filming, Editing"), ("Format", T("format")), ("Year", "2026"), ("Tools", f"{T('cameras')}, {T('software')}")],
        brief=f"<p>{T('What New Mexico House needed from the footage: highlights, full sets, social clips?')}</p>",
        did=[("Multi-camera filming", f"{T('Number of cameras, crew, audio setup')}"),
             ("Editing", "intercutting between camera angles into a finished piece.")],
        result=f"<p>{T('How the client used the video.')}</p>",
        stills=["LiveEvents/LiveEvents1.jpg", "LiveEvents/LiveEvents2.jpg", "LiveEvents/LiveEvents3.jpg"],
        stills_note="Stills here are from other events. Swap in SXSW stills.",
        services=["events", "post"], cta="Have an event that needs covering?",
    ),
    dict(
        slug="bark-vr-fundraiser", title="VR Fundraiser Experience", crumb="VR for Events",
        seo_title="Bark VR Fundraiser: VR180 Experience &amp; Quest App",
        desc="A VR180 experience and custom Quest app for Bark's fundraiser, filmed, built and run on-site by Forrest Brennan.",
        lede="A VR180 experience for Bark's fundraiser. Guests put on a headset and were taken straight into the story, with no menus and no setup.",
        yt=None, thumb="VRforEvents/VR screening 02.jpg", alt="Guests watching VR at a Bark fundraiser",
        tags=["VR180", "Quest App", "On-site"],
        facts=[("Client", "Bark"), ("Role", "VR180 Filming, Editing, App, On-site"), ("Format", "VR180 on Meta Quest"), ("Year", "2025"), ("Tools", f"{T('camera')}, Unity")],
        brief=f"<p>{T('What Bark wanted guests to feel or see, and why VR.')}</p>",
        did=[("VR180 filming and post-production", f"{T('Where it was filmed')}"),
             ("Custom Quest app", "a player that opens straight into the film, so guests just put the headset on."),
             ("On-site support", "headset setup and guided demos for guests at the fundraiser.")],
        result=f"<p>{T('How many guests watched it, and any result for the fundraiser.')} The finished experience is Bark's to reuse at future events.</p>",
        stills=["VRforEvents/PXL_20251108_221519960.MP.jpg", "VRforEvents/PXL_20251108_233637269.MP.jpg", "VRforEvents/VR screening 04.jpg"],
        services=["events", "apps"], cta="Want guests talking about your event?",
    ),
    dict(
        slug="one-motorcycle-show", title="The One Motorcycle Show in VR180", crumb="VR180 Filming &amp; Editing",
        seo_title="The One Motorcycle Show in VR180",
        desc="VR180 filming and editing at The One Motorcycle Show by Forrest Brennan.",
        lede=f"A live event filmed in VR180, so viewers can stand in the middle of The One Motorcycle Show. {T('One sentence on who it was for.')}",
        yt="REx95X8Axuk", thumb="ImmersiveFilming/OneMoto.jpg", alt="The One Motorcycle Show filmed in VR180",
        tags=["VR180 Filming", "Editing"],
        facts=[("Client", T("client")), ("Role", "VR180 Filming, Editing"), ("Format", "VR180"), ("Year", T("year")), ("Tools", f"{T('camera')}, {T('software')}")],
        brief=f"<p>{T('Who it was made for and why VR180.')}</p>",
        did=[("VR180 filming", f"at a busy live event, placing the camera where viewers feel part of the crowd. {T('Camera')}"),
             ("Editing", f"{T('Anything else')}")],
        result=f"<p>{T('Where it was shown and the response.')}</p>",
        stills=["ImmersiveFilming/Forrest3.jpg", None, None],
        services=["filming", "events"], cta="Want your event filmed in VR?",
    ),
    dict(
        slug="fake-cowboy", title="Fake Cowboy", crumb="Music Video Editing",
        seo_title="Fake Cowboy: Music Video for Isabeau Waia'u Walker",
        desc="Music video for Fake Cowboy by Isabeau Waia'u Walker, edited by Forrest Brennan.",
        lede=f"Music video for Isabeau Waia'u Walker's Fake Cowboy. {T('One sentence on the video.')}",
        yt="P5bROOq-U7U", thumb="ProjectThumbnails/MusicVideo.jpg", alt="Fake Cowboy music video still",
        tags=["Editing"],
        facts=[("Artist", "Isabeau Waia'u Walker"), ("Role", "Editing"), ("Format", "Music video"), ("Year", T("year")), ("Tools", T("software"))],
        brief=f"<p>{T('What the artist wanted the video to feel like.')}</p>",
        did=[("Editing", f"{T('How you cut it: pacing to the track, colour, effects')}")],
        result=f"<p>{T('Views, release, or anything the artist said.')}</p>",
        stills=[None, None, None],
        services=["post"], cta="Have a song that needs a video?",
    ),
    dict(
        slug="virtual-tour", title="Rebel Spirit Virtual Tour", crumb="VR App &amp; Virtual Tour",
        seo_title="Rebel Spirit: Interactive VR App &amp; Web Virtual Tour",
        desc="An interactive virtual tour of Rebel Spirit's sustainable farm, built as an 8K stereoscopic Quest app and a web tour with Unity and 3D Vista.",
        lede="An interactive tour of Rebel Spirit's sustainable farm in Junction City, Oregon, in two versions: an 8K stereoscopic app for VR headsets and a web tour that works on any phone or computer.",
        yt=None, thumb="ProjectThumbnails/AppDev.jpg", alt="Interactive virtual tour interface",
        tags=["3D Vista", "Unity"],
        tour_link="https://storage.net-fs.com/hosting/7758220/0/",
        facts=[("Client", "Rebel Spirit"), ("Role", "360° &amp; VR180 Filming, Drone, Editing, App Development"), ("Format", "8K stereo VR app + web tour"), ("Year", T("year")), ("Tools", "Unity, 3D Vista")],
        brief="<p>Rebel Spirit, a sustainable cannabis farm, wanted a compelling way to share their story with the industry, starting at MJ Biz Con in Las Vegas.</p>",
        did=[("On-site filming", "with drones, 360° cameras, a VR180 rig and audio gear: immersive interviews with the founders and head growers, a behind-the-scenes look at their award-winning pre-roll production, and drone panoramas of the property."),
             ("Editing and graphics", "combining 360° video, VR180, drone panoramas and Rebel Spirit's own photos, with custom graphics and picture-in-picture inserts that reuse their existing media inside the tour."),
             ("Two builds", "a Unity app for VR headsets and a 3D Vista web tour, so people can explore it with or without a headset.")],
        result="<p>The tour debuted at MJ Biz Con in Las Vegas, one of the cannabis industry's biggest events, showing Rebel Spirit's sustainability practices in a way that helped them connect with industry leaders and customers. <a href=\"https://storage.net-fs.com/hosting/7758220/0/\" target=\"_blank\" rel=\"noopener\">Try the web version</a>.</p>",
        stills=["AppDev/AppDev4.jpg", "AppDev/AppDev3.jpg", None],
        stills_note="Check these stills are from Rebel Spirit, or swap them.",
        services=["apps", "filming"], cta="Want people to explore a place from anywhere?",
    ),
    dict(
        slug="memories-of-a-dive", title="Memories of a Dive", crumb="Underwater 360°, Dome &amp; VR",
        seo_title="Memories of a Dive: Underwater 360° Film for Dome and VR",
        desc="Memories of a Dive, an immersive scuba film shot in Thailand's Andaman Sea in 360°, released in fulldome and VR headset versions.",
        lede="An immersive film that takes audiences scuba diving in the Andaman Sea, among sea turtles, lionfish, clownfish and swirling barracuda, as the divers recall what the ocean means to them.",
        yt="ivntYLB7vKs", thumb=W("633af0_b9602a29ca2b4f0fa25f7ea506c587f3~mv2.jpg"), alt="Scuba diver in Memories of a Dive",
        tags=["Underwater 360°", "Drone", "Dome", "VR"], cat="filming drone post",
        facts=[("Client", "Original film"), ("Role", "Underwater 360° Filming, Drone, Editing, Finishing"), ("Format", "Fulldome and VR, 20 and 9 min cuts"), ("Year", T("year")), ("Tools", "Insta360, DJI Mavic 3 Pro, Premiere, Resolve")],
        brief="<p>Diving is an experience I'll never tire of. This film is an attempt to give a glimpse of that feeling to people who have never been underwater, and to remind divers why they go back.</p>",
        did=[("Underwater 360° filming", "nearly a week on a boat off Thailand's western coast, diving three times a day with Insta360 cameras, plus a DJI Mavic drone for the views above the water."),
             ("Dome conversion", "shot by shot, so the main subjects land where they should on the dome."),
             ("Editing and finishing", "edited in Premiere, with VFX, colour and sound finished in DaVinci Resolve, set to an orchestral score.")],
        result="<p>Two versions, one for fulldome (festivals, planetariums and events) and one for VR headsets like the Quest 3, each in a 20-minute and a 9-minute cut so programmers can fit it to their audience.</p>",
        stills=["ImmersiveFilming/Forrest2.jpg", "ImmersiveFilming/Dom1.jpg", None],
        services=["filming", "post"], cta="Have a dome or headset audience to reach?",
    ),
    dict(
        slug="when-we-were-ocean", title="When We Were Ocean", crumb="Dome, VR180 &amp; Live Performance",
        seo_title="When We Were Ocean: Dome Films and VR for a Live Show at OMSI",
        desc="When We Were Ocean, a live dance performance in OMSI's Kendall Planetarium with dome films and a synchronized VR180 experience by Forrest Brennan.",
        lede="A live dance and music performance inside OMSI's 52-foot Kendall Planetarium dome, timed to 360° dome films and synchronized with a custom XR experience.",
        yt="jQaHKQuEBAA", thumb=W("633af0_cf427f9d6c824d73b358d65a7c5324b9~mv2.jpg"), alt="Dancers and audience under the OMSI planetarium dome",
        tags=["Dome", "VR180", "Live Show"], cat="filming post",
        facts=[("Client", '<a href="https://prolabdance.com/" target="_blank" rel="noopener">ProLab Dance</a>, directed by Laura Cannon'), ("Role", "VR Filming, Dome Conversion, Live VR"), ("Format", "Fulldome + VR180"), ("Venue", "OMSI Kendall Planetarium"), ("Tools", "VR180 rig, custom skateboard and gimbal rig")],
        brief="<p>ProLab Dance invited audiences on a journey through different states of being human, with live dancers and musicians performing alongside dome films. Dome films were by Fernanda D'Agostino and Hungry Mantis.</p>",
        did=[("Origins, the VR film", "shot inside an old wind turbine blade with a custom rig built from a VR180 camera, a skateboard, a gimbal and a motorized monopod, followed by months of experimental post-production with tracked 3D elements."),
             ("Dome conversion", "converting VR and traditional footage to project correctly in the dome."),
             ("Live VR", "running the VR component every night of the show, including a \"seed pod chair\" that let dancers gently move and embrace viewers in time with the film.")],
        result="<p>Origins premiered internationally at the FIVARS 2023 film festival in Toronto before becoming part of the full show at OMSI.</p>",
        stills=["ImmersiveFilming/Forrest5.jpg", W("633af0_c8706997f16746649ee2f37a3d98a26a~mv2.jpg", 900), W("633af0_2c27f7ed7ea5400a9dd22c68d215faca~mv2.jpg", 900)],
        stills_note="Photos from the show by Rowdy Webb. Check the credit and swap if needed.",
        services=["filming", "post", "events"], cta="Planning a live show with immersive visuals?",
    ),
    dict(
        slug="full-circle-omsi", title="Full Circle: Youth 360° Films at OMSI", crumb="360° Education &amp; Dome Conversion",
        seo_title="Full Circle: Youth 360° Films in the OMSI Dome",
        desc="A 360° filmmaking workshop with houseless youth for Outside the Frame and Open Signal, ending in a dome screening at OMSI for over 200 people.",
        lede="Teaching houseless youth in Portland to make their first 360° films, then converting those films for a dome premiere at OMSI's Kendall Planetarium.",
        yt=None, thumb=W("633af0_44def24e55264699b8bda34fc3c24d2b~mv2.png"), alt="Outside the Frame 360° film workshop",
        watch_url="https://vimeo.com/showcase/8840554", watch_label="Watch the films on Vimeo",
        tags=["Teaching", "Dome Conversion", "360° Post"], cat="post",
        facts=[("Client", "Outside the Frame and Open Signal"), ("Role", "Instruction, 360° Post, Dome Conversion"), ("Format", "360° films + fulldome"), ("Year", "2022"), ("Venue", "OMSI Kendall Planetarium")],
        brief="<p>Outside the Frame asked for help teaching young filmmakers about VR storytelling, ending with a public screening of their work.</p>",
        did=[("Hands-on instruction", "showing inspiring 360° films, then teaching camera operation. Each student wrote a shot list and storyboard, and teams went out to make several short films and a virtual tour."),
             ("360° post-production", "editing and finishing the students' films."),
             ("Dome conversion", "each film needed its own fixes to work in the dome: compensating for the crop without adding too much distortion, re-tilting shots, and re-creating VFX and animations so they fit. Finished in 5.1 surround with an audio engineer.")],
        result="<p>Over 200 people came to the dome screening on June 2, 2022. For some of the youth filmmakers it was their first time showing a film to an audience.</p>",
        stills=[W("633af0_8ba6f261855d46e99b1ca9aa7122d590~mv2.jpeg"), W("633af0_09b631c7580f4cb4b8c70ed9a8a480ab~mv2.jpg", 900), None],
        stills_note="Screening photo by Makayla Caldwell for Outside the Frame.",
        services=["post", "events"], cta="Have a 360° film you'd like to screen in a dome?",
    ),
    dict(
        slug="jordan-schnitzer-museum", title="Jordan Schnitzer Museum of Art Virtual Tour", crumb="360° Virtual Tour",
        seo_title="Jordan Schnitzer Museum of Art: 360° Virtual Tour",
        desc="A 360° virtual tour and video walkthroughs of the Jordan Schnitzer Museum of Art at Portland State University, built from 150+ panoramas.",
        lede="A Covid-safe way to visit the Jordan Schnitzer Museum of Art at Portland State University: a virtual tour as close as possible to walking through the gallery yourself.",
        yt=None, thumb=W("633af0_e7dbde8bffdf4612b0c7102cb3d53077~mv2.png"), alt="Jordan Schnitzer Museum of Art 360° virtual tour",
        tags=["360° Photo", "Virtual Tour"], cat="apps",
        facts=[("Client", '<a href="https://www.pdx.edu/museum-of-art/" target="_blank" rel="noopener">JSMA, Portland State University</a>'), ("Role", "360° Photography, Stitching, Tour Build, 360° Video"), ("Format", "Web virtual tour + 360° video"), ("Year", T("year")), ("Tools", "DSLR pano rig, 3D Vista")],
        brief="<p>After months closed to the public, the museum needed a way to show its newest exhibitions that was safe, true to a real walk through the gallery, and open to a wide audience.</p>",
        did=[("150+ panoramas", "documenting every work of art in the two-story gallery with DSLR cameras and a custom pano rig."),
             ("Clean-up", "stitching every image and removing the tripod, reflections and shadows for a seamless view."),
             ("Two virtual tours", "one per exhibit, with hotspots for artist information and easy navigation."),
             ("360° video walkthroughs", "of each exhibit for PSU's YouTube channel, including the Award Winning Student Exhibition with narration from each artist.")],
        result=f"<p>{T('How long the tour ran, visitor numbers, or anything the museum said.')}</p>",
        stills=[W("633af0_c49d9c512d87446f939d0e266995a244~mv2.jpg"), None, None],
        services=["apps", "filming"], cta="Want people to visit your space from anywhere?",
    ),
    dict(
        slug="kaiser-permanente", title="Kaiser Permanente VR", crumb="360° Filming &amp; Post",
        seo_title="Kaiser Permanente: 360° Hospital Filming for a VR Tour",
        desc="360° filming in Kaiser Permanente hospitals in Oregon, California, DC and Colorado for a VR sales tour built by Platform XR.",
        lede="360° scenes filmed in Kaiser Permanente hospitals across four states, used to build a virtual tour that served as a sales tool during Covid-19.",
        yt=None, thumb=W("633af0_e8d019e6568942df9e73e563093b67bd~mv2.png"), alt="Kaiser Permanente 360° hospital scene",
        watch_url="https://kpvr.org/", watch_label="See the Kaiser Permanente VR tour",
        tags=["360° Filming", "HDR", "Clean-up"], cat="filming post",
        facts=[("Client", "Kaiser Permanente, with Platform XR"), ("Role", "360° Filming, HDR, Clean-up"), ("Format", "360° video"), ("Locations", "OR, CA, DC, CO"), ("Tools", T("camera"))],
        brief="<p>Kaiser Permanente and Platform XR needed 360° scenes from real facilities to build a virtual tour, at a time when visiting in person wasn't possible.</p>",
        did=[("Filming on location", "travelling to Kaiser sites across the US and working around medical staff during Covid-19. Scenes were recreated with real doctors and nurses."),
             ("HDR", "filming multiple exposures for mixed indoor and outdoor light, then combining them into HDR 360° video."),
             ("Clean-up", "removing seam lines, tripods, and any moments showing members or patients.")],
        result="<p>Platform XR built the final virtual tour from the footage for Kaiser's sales team.</p>",
        stills=[W("633af0_f2f06349025f43f091a687e9dba187b5~mv2.png"), None, None],
        services=["filming", "post"], cta="Need to show a space people can't visit?",
    ),
    dict(
        slug="polys-led-stage", title="The Polys: LED Stage Backdrop", crumb="3D Animation for an XR Stage",
        seo_title="The Polys WebXR Awards: 3D Backdrop for an LED XR Stage",
        desc="Original 3D-animated video backdrop made in Blender for a live dance performance on an LED XR stage at the Polys WebXR Awards.",
        lede="An original 3D-animated backdrop for a live dance performance on an LED XR stage, honouring Ombudsperson of the Year Brittan Heller at the Polys WebXR Awards.",
        yt=None, thumb=W("633af0_af09b40bef4544c99b9dbb1a029b239a~mv2.png"), alt="Dancer in front of an LED stage backdrop at the Polys",
        tags=["Blender", "3D Animation", "LED Stage"], cat="post vfx",
        facts=[("Client", '<a href="https://www.doubleeye.co/" target="_blank" rel="noopener">Double Eye Studios</a> (Kiira Benzing)'), ("Role", "3D Modeling &amp; Animation"), ("Format", "LED XR stage"), ("Venue", "ZeroSpace"), ("Tools", "Blender")],
        brief="<p>Director Kiira Benzing wanted a mixed-media live dance performance about data privacy and protection, with a stunning, original video backdrop to tell the story alongside the dancers.</p>",
        did=[("3D modeling and animation", "in Blender, designed to work with the choreography."),
             ("Playback on the LED stage", "working with ZeroSpace to make sure the content played properly on the fixed-install stage.")],
        result=f"<p>{T('How the performance went, or a link to video of it.')}</p>",
        stills=[None, None, None],
        services=["post", "events"], cta="Need visuals for a stage or LED wall?",
    ),
    dict(
        slug="new-dew-live-360", title="New Dew: Live in 360°", crumb="360° Music Video",
        seo_title="New Dew: 360° Live Music Video at Super Secret Studios",
        desc="A 360° music video of the jazz band New Dew, with a picture-in-picture option to switch between 360° and a traditional view.",
        lede="A 360° performance video of the jazz band New Dew, made for music lovers stuck at home during the pandemic, where viewers can choose between the 360° room and a traditional view.",
        yt=None, thumb=W("633af0_bbda1c6f1a9646f1a78723493f821df0~mv2.png"), alt="New Dew performing in 360°",
        tags=["360° Filming", "Music", "Editing"], cat="filming post",
        facts=[("Client", "Super Secret Studios"), ("Artist", "New Dew"), ("Role", "360° Filming, Editing"), ("Format", "360° + picture-in-picture"), ("Year", T("year"))],
        brief="<p>Super Secret Studios, a Portland recording studio for independent artists, wanted something fun and unique for fans who couldn't go to shows.</p>",
        did=[("Filming", "two 360° cameras in the room plus a traditional camera operator. A wireless 360° monitoring setup let the crew step out and keep a safe distance from the band."),
             ("Editing", "a picture-in-picture effect so viewers can watch the room in 360° or focus on the traditional view.")],
        result=f"<p>{T('Where it was released, views, or response.')}</p>",
        stills=[None, None, None],
        services=["filming", "post"], cta="Want your band's performance filmed in 360°?",
    ),
    dict(
        slug="awe-eu-2022", title="AWE EU 2022 Interviews", crumb="Event Interviews &amp; 360°",
        seo_title="AWE EU 2022: Interviews and 360° Event Coverage",
        desc="20+ interviews in 3 days at AWE EU 2022 for Awesome Future, edited for social media, plus 360° coverage of the event.",
        lede="More than 20 interviews in 3 days with key people in the XR industry at AWE EU 2022, hosted by Nathan Bowser, plus 360° coverage of the show floor.",
        yt="IGj5_k2Uqhg", thumb=W("633af0_1211cea62d7d499ca24bf75ec95aff1f~mv2.png"), alt="Interview at AWE EU 2022",
        tags=["Multi-cam Interviews", "360°", "Social Edits"], cat="filming post",
        facts=[("Client", "Awesome Future and AWE"), ("Role", "Multi-cam Filming, 360°, Editing"), ("Format", "4K interviews + 360° video"), ("Year", "2022"), ("Tools", "4K cameras, pro audio")],
        brief="<p>Awesome Future and AWE needed interviews with leading voices in XR, plus general event coverage, ready for release across social platforms.</p>",
        did=[("Multi-camera interviews", "4K cameras and professional microphones, several interviews a day."),
             ("Editing for every platform", "each interview cut into multiple versions for nearly every social media outlet."),
             ("360° event coverage", "of the show itself. The video above is the 360° piece.")],
        result="<p>Over 20 interviews filmed in 3 days and released across social media.</p>",
        stills=[None, None, None],
        services=["events", "post"], cta="Need interviews filmed at your conference?",
    ),
    dict(
        slug="airway-science-for-kids", title="Airway Science for Kids", crumb="Nonprofit Video",
        seo_title="Airway Science for Kids: Fundraising and Program Videos",
        desc="Two videos for Airway Science for Kids explaining their aviation and STEM programs, used online and at fundraising events.",
        lede="Two videos explaining Airway Science for Kids' programs to the public, made to raise money at a fundraising event.",
        yt=None, thumb=W("633af0_19d1d86c9c9e4be2b4c944f7fc01a489~mv2.png"), alt="Student at Airway Science for Kids",
        tags=["Filming", "Interviews", "Editing"], cat="filming post",
        facts=[("Client", "Airway Science for Kids (ASK)"), ("Role", "Filming, Interviews, Editing"), ("Format", "Two short videos"), ("Year", T("year")), ("Tools", T("camera"))],
        brief="<p>ASK needed videos that explain its programs to a general audience and help raise money at a fundraising event.</p>",
        did=[("Two days of filming", "at the North Portland location, interviewing students and educators."),
             ("Programs on camera", "students learning to run flight simulators, building and flying drones, and creating 3D-modeled jewellery."),
             ("Editing", "two standalone videos.")],
        result="<p>Both videos now live online and play at ASK's fundraising events.</p>",
        stills=[None, None, None],
        services=["filming", "post"], cta="Need a video that helps raise money?",
    ),
]

PLACEHOLDERS = ["Large still from the project", "Behind the scenes", "Another still"]


def page(p, nxt):
    title_txt = html.unescape(p["title"]) if "todo" not in p["title"] else "Virtual Tour"
    if p.get("yt"):
        start = f' data-start="{p["start"]}"' if p.get("start") else ""
        hero = f'''<div class="video-embed" data-yt="{p["yt"]}"{start} data-title="{html.escape(title_txt)}" role="button" tabindex="0" aria-label="Play video: {html.escape(title_txt)}">
                <img src="{SRC(p["thumb"])}" alt="{p["alt"]}">
                <span class="play" aria-hidden="true">▶</span>
            </div>
            <a class="watch-link" href="https://www.youtube.com/watch?v={p["yt"]}{'&amp;t=' + str(p['start']) if p.get('start') else ''}" target="_blank" rel="noopener">Watch on YouTube ↗</a>{f' <span class="watch-link">· {p["note"]}</span>' if p.get("note") else ""}'''
    else:
        extra = (f'<a class="watch-link" href="{p["tour_link"]}" target="_blank" rel="noopener">Explore the web tour ↗</a>' if p.get("tour_link")
                 else f'<a class="watch-link" href="{p["watch_url"]}" target="_blank" rel="noopener">{p["watch_label"]} ↗</a>' if p.get("watch_url")
                 else f'<p class="watch-link">{T("No video linked yet. Add a YouTube link, or keep this as a photo.")}</p>')
        hero = f'''<div class="video-embed is-still">
                <img src="{SRC(p["thumb"])}" alt="{p["alt"]}">
            </div>
            {extra}'''
    facts = "\n".join(f"                <div><dt>{k}</dt><dd>{v}</dd></div>" for k, v in p["facts"])
    did = "\n".join(f"                        <li><strong>{k}</strong>: {v}</li>" for k, v in p["did"])
    stills = []
    for i, s in enumerate(p["stills"]):
        stills.append(f'<img src="{SRC(s)}" alt="" loading="lazy">' if s else f'<div class="ph">{PLACEHOLDERS[i]}</div>')
    stills_html = "\n                ".join(stills)
    stills_note = f'\n            <p class="watch-link">{T(p["stills_note"])}</p>' if p.get("stills_note") else ""
    services = "\n".join(
        f'                    <a class="related-link" href="../../{SERVICES[s][0]}"><div><small>Service</small><span>{SERVICES[s][1]}</span></div><span>→</span></a>'
        for s in p["services"])
    ntags = "".join(f"<span>{t}</span>" for t in nxt["tags"])
    nplain = html.unescape(nxt["title"]) if "todo" not in nxt["title"] else "Virtual Tour"
    ld = ""
    if p.get("yt"):
        ld = f'''

    <!-- Structured data: lets Google show this video with a preview in search results -->
    <script type="application/ld+json">
    {json.dumps({"@context": "https://schema.org", "@type": "VideoObject", "name": title_txt,
                 "description": html.unescape(p["desc"]),
                 "thumbnailUrl": (p["thumb"] if p["thumb"].startswith("http") else "https://forrestbrennan.com/assets/images/" + p["thumb"].replace(" ", "%20")),
                 "uploadDate": "TODO-YYYY-MM-DD", "embedUrl": "https://www.youtube.com/embed/" + p["yt"],
                 "creator": {"@type": "Person", "name": "Forrest Brennan"}}, indent=4, ensure_ascii=False).replace(chr(10), chr(10) + "    ")}
    </script>'''
    return f'''<!DOCTYPE html>
<html lang="en">
<head>
    <meta charset="UTF-8">
    <meta name="viewport" content="width=device-width, initial-scale=1.0">
    <meta name="robots" content="noindex">
    <title>{p["seo_title"]} | Forrest Brennan</title>
    <meta name="description" content="{p["desc"]}">
    <link rel="icon" type="image/png" href="../../../favicon.png">
    <link rel="preconnect" href="https://fonts.googleapis.com">
    <link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
    <link href="https://fonts.googleapis.com/css2?family=Outfit:wght@200;300;400;500&display=swap" rel="stylesheet">
    <link rel="stylesheet" href="../../css/site.css">
</head>
<body>
    <div class="mock-banner">Redesign mockup: project page. Highlighted text is a placeholder for you to fill in.</div>

    <header class="site-header">
        <div class="wrap">
            <a href="../../index.html" class="logo">Forrest Brennan</a>
            <button class="menu-toggle" aria-expanded="false" aria-controls="nav">Menu</button>
            <nav class="nav" id="nav" aria-label="Main">
                <a href="../../index.html#work" aria-current="page">Work</a>
                <a href="../../index.html#services">Services</a>
                <a href="../../index.html#about">About</a>
                <a href="../../../contact.html" class="btn">Start a project</a>
            </nav>
        </div>
    </header>

    <main>
        <div class="wrap">
            <p class="crumbs"><a href="../../index.html#work">Work</a> / {p["crumb"]}</p>

            <div class="project-head">
                <h1>{p["title"]}</h1>
                <p class="lede">{p["lede"]}</p>
            </div>

            {hero}

            <dl class="facts">
{facts}
            </dl>

            <div class="project-body">
                <h2>The brief</h2>
                <div class="prose">
                    {p["brief"]}
                </div>

                <h2>What I did</h2>
                <div class="prose">
                    <ul>
{did}
                    </ul>
                </div>

                <h2>The result</h2>
                <div class="prose">
                    {p["result"]}
                </div>
            </div>

            <div class="stills">
                {stills_html}
            </div>{stills_note}
        </div>

        <section class="related">
            <div class="wrap">
                <div class="section-head"><h2>Services on this project</h2></div>
                <div class="related-grid">
{services}
                </div>
            </div>
        </section>

        <section class="related">
            <div class="wrap next-project">
                <div>
                    <p class="eyebrow">Next project</p>
                    <h2>{nxt["title"]}</h2>
                    <div class="tags">{ntags}</div>
                </div>
                <a href="../{nxt["slug"]}/" class="work-thumb" aria-label="Next project: {html.escape(nplain)}"><img src="{SRC(nxt["thumb"])}" alt="" loading="lazy"></a>
            </div>
        </section>

        <section class="cta">
            <div class="wrap cta-box">
                <h2>{p["cta"]}</h2>
                <div class="actions">
                    <a href="https://calendly.com/forresttbrennan/30min" class="btn btn--accent" target="_blank" rel="noopener">Book a 30-min call</a>
                    <a href="../../../contact.html" class="btn">Send a message</a>
                </div>
            </div>
        </section>
    </main>

    <footer class="site-footer">
        <div class="wrap">
            <span>© 2026 Forrest Brennan</span>
            <nav aria-label="Footer">
                <a href="../../index.html#work">Work</a>
                <a href="../../index.html#services">Services</a>
                <a href="../../index.html#about">About</a>
                <a href="../../../contact.html">Contact</a>
            </nav>
        </div>
    </footer>

    <script src="../../js/site.js"></script>{ld}
</body>
</html>
'''


for i, p in enumerate(P):
    if p["slug"] == "burnside-bridge":
        continue
    nxt = P[(i + 1) % len(P)]
    d = os.path.join(ROOT, "work", p["slug"])
    os.makedirs(d, exist_ok=True)
    with open(os.path.join(d, "index.html"), "w") as f:
        f.write(page(p, nxt))
    print("wrote", p["slug"])
