# rules.py

RULES = {
    "FaceShape": {
        "Round": {
            "Goal": "Add structure and lift to soften roundness",
            "Contour": "Apply along outer perimeter — temples, under cheekbones, and jawline — blending upward.",
            "Blush": "Apply one to two fingers away from nose, sweep from apples toward ears and blend down.",
            "Highlight": "Bridge of nose, high cheekbones, chin, and center forehead.",
            "Finish": "Matte contour, soft shimmer highlighter.",
            "ColorTone": "Warm bronze or peach tones to sculpt naturally."
        },
        "Oval": {
            "Goal": "Enhance natural balance and structure.",
            "Contour": "Light contour under cheekbones, hairline, and jawline — minimal sculpting.",
            "Blush": "Apply softly on apples and sweep slightly upward along cheekbones.",
            "Highlight": "Top of cheeks, bridge of nose, and cupid’s bow.",
            "Finish": "Soft satin or natural glow.",
            "ColorTone": "Neutral rose or soft coral tones."
        },
        "Oblong": {
            "Goal": "Reduce appearance of length; create width.",
            "Contour": "Contour top of forehead, under cheekbones, and jawline to shorten face.",
            "Blush": "Apply on apples, blend outward horizontally toward ears.",
            "Highlight": "Apply to high cheeks only; avoid forehead and chin highlight.",
            "Finish": "Matte contour; soft glow highlight.",
            "ColorTone": "Warm coral or soft pink blush to add width visually."
        },
        "Heart": {
            "Goal": "Balance wider forehead and narrower chin.",
            "Contour": "Contour temples and upper forehead; light contour on chin tip if pointed.",
            "Blush": "One to two fingers from nose; sweep from apple toward ear and blend down.",
            "Highlight": "Cheekbones, nose bridge, cupid’s bow, and jawline.",
            "Finish": "Natural satin finish.",
            "ColorTone": "Soft pink or warm peach tones."
        },
        "Square": {
            "Goal": "Soften angular jawline and temples.",
            "Contour": "Apply to temples and jaw corners; blend upward for softer edges.",
            "Blush": "Small circular motion on middle of cheekbone, then sweep lightly outward.",
            "Highlight": "In 'C' shape from temples to cheekbones.",
            "Finish": "Velvety matte contour, luminous highlighter.",
            "ColorTone": "Warm rose or bronze blush to add softness."
        }
    },

    "EyeShape": {
        "Round": {
            "Goal": "Elongate eyes and balance width.",
            "Eyeliner": "Keep line thin at inner corner, slightly thicker toward outer; minimal upward wing.",
            "Eyeshadow": "Light on lids, deeper in crease and lower lash line to elongate shape.",
            "Mascara": "Focus on outer lashes to stretch eyes sideways.",
            "Finish": "Matte or satin shadows.",
            "ColorTone": "Neutral browns or taupe for depth."
        },
        "Monolid": {
            "Goal": "Add definition and visible depth.",
            "Eyeliner": "Draw close to lash line; smudge outward softly at corners.",
            "Eyeshadow": "Gradient — lighter inner, darker outer; matte base + shimmer lid center.",
            "Mascara": "Curl lashes for lift.",
            "Finish": "Soft shimmer or satin.",
            "ColorTone": "Warm neutrals, bronze, or rose-gold."
        },
        "Hooded": {
            "Goal": "Make lid appear more visible and eyes lifted.",
            "Eyeliner": "Thin line along lash line; subtle wing angled slightly upward.",
            "Eyeshadow": "Create new crease slightly above natural fold with matte shade; shimmer on mobile lid.",
            "Mascara": "Focus on top lashes to open eyes.",
            "Finish": "Matte crease, shimmer lid.",
            "ColorTone": "Soft mauve, brown, or champagne tones."
        },
        "Upturned": {
            "Goal": "Emphasize lifted outer corners.",
            "Eyeliner": "Follow natural upward flick; balanced inner liner taper.",
            "Eyeshadow": "Dark shade outer half, shimmer inner corner.",
            "Mascara": "Even coat; emphasise outer lashes.",
            "Finish": "Soft shimmer for balance.",
            "ColorTone": "Warm copper, gold, or rose tones."
        },
        "Downturned": {
            "Goal": "Lift outer corners.",
            "Eyeliner": "Apply liner that flicks upward at outer corner; avoid dragging down.",
            "Eyeshadow": "Focus dark shadow on outer corner, blending upward.",
            "Mascara": "Emphasize outer lashes with curl and lift.",
            "Finish": "Matte or shimmer lid with upward blending.",
            "ColorTone": "Neutral browns, bronze, or warm plum."
        },
        "Almond": {
            "Goal": "Enhance natural symmetry; most versatile.",
            "Eyeliner": "Full lash line; thicker outer end; cat-eye works perfectly.",
            "Eyeshadow": "Any style — gradient, smokey, or single shadow looks.",
            "Mascara": "Even application; optional extra outer lift.",
            "Finish": "Matte or shimmer — all flattering.",
            "ColorTone": "Earthy tones, bronze, mauve, or jewel hues."
        }
    },

    "LipShape": {
        "Wide": {
            "Goal": "Minimize perceived width; focus toward center.",
            "LipLiner": "Apply just inside natural lip line.",
            "Lipstick": "Use subtle or muted tones; apply gloss only to center for focus.",
            "Finish": "Matte or semi-matte.",
            "ColorTone": "Cool pinks, nudes, mauves."
        },
        "Thin": {
            "Goal": "Create fullness and plumpness.",
            "LipLiner": "Slightly overline just outside natural border; focus on Cupid’s bow and bottom lip center.",
            "Lipstick": "Use medium or bright tones; add gloss or highlight to center.",
            "Finish": "Glossy or satin finish.",
            "ColorTone": "Warm pinks, corals, or soft reds."
        }
    },

    # Male-specific style recommendations
    "BeardStyles": {
        "Square": {
            "best": ["Circle Beard", "Royale Beard", "Goatee"],
            "bad": ["Wide Full Beard"]
        },
        "Round": {
            "best": ["VanDyke Beard", "Balbo Beard", "Anchor Beard"],
            "bad": ["Cheek Full Beard"]
        },
        "Oval": {
            "best": ["Stubble Beard", "Chevron"],
            "bad": ["Long Beard"]
        },
        "Heart": {
            "best": ["Full Beard"],
            "bad": ["Goatee"]
        },
        "Oblong": {
            "best": ["Full/Boxed Beard"],
            "bad": ["Long/Pointed"]
        }
    },

    "GlassesStyles": {
        "Round": {
            "best": ["Rectangular Glasses", "Classic Square Glasses"],
            "bad": ["Round Frames", "Small Frames"]
        },
        "Square": {
            "best": ["Round Glasses", "Oval Glasses"],
            "bad": ["Boxy Frames", "Angular Frames"]
        },
        "Oval": {
            "best": ["Clubmaster Glasses", "Square Glasses"],
            "bad": ["Oversized Frames", "Narrow Frames"]
        },
        "Oblong": {
            "best": ["Clubmaster Glasses", "Square Glasses"],
            "bad": ["Oversized Frames", "Narrow Frames"]
        },
        "Heart": {
            "best": ["Semi-Rimless Frames", "Oval Glasses"],
            "bad": ["Top-Heavy Frames", "Wide Frames"]
        }
    },

    "HairstyleStyles": {
        "Round": {
            "best": ["Pompadour", "Faux Hawk", "High Fade with Volume on Top", "Quiff"],
            "bad": ["Buzz Cut", "Bowl Cut", "Flat Fringe"]
        },
        "Oval": {
            "best": ["Crew Cut", "Side Part", "Pompadour", "Slick Back"],
            "bad": ["Fringes Covering Forehead", "Overly Long Bangs"]
        },
        "Oblong": {
            "best": ["Side Part", "Textured Crop", "Medium Length Layered Cut"],
            "bad": ["Long Top with Short Sides", "High Pompadour"]
        },
        "Heart": {
            "best": ["Textured Fringe", "Side Swept Bangs", "Medium Length Layered Hair"],
            "bad": ["Slicked Back", "High Volume Top"]
        },
        "Square": {
            "best": ["Classic Undercut", "Side Part", "Short Comb Over", "Buzz Cut"],
            "bad": ["Flat Top", "Boxy or Angular Cuts"]
        }
    }
}
