# Discovery art defect checklist

The quality target is a deliberate Roblox render with traceable poses, meshes, material response and graphic layers. Review your own previous Steal a Character icons alongside [[Measured icon art direction from three games]] and [[Measured wide thumbnail composition and hierarchy]]. A synthetic-looking result often combines several visible defects. Diagnose the earliest layer that created each issue.

| Symptom | Diagnose in | Repair |
| --- | --- | --- |
| Carried character has a huge hand, stretched neck or extra joint | Side and front orthographic views. Compare the render mesh to the actual source rig. | Use imported source rig and authored carry binding. Resolve perspective with distance/focal length. Lock each character's proportions. |
| Grip hovers, wrist bends backwards or reward intersects chest | Full-size raw render, profile and overhead views | Set the carry anchor before posing elbows. Move rig or constraint until block hands support believable weight. |
| Face looks painted, hair melts or an accessory changes shape | Isolated asset next to the game screenshot | Re-render the approved textures, face decal and geometry. Preserve source UVs, eye planes and accessory shape. |
| Feet slide or every model seems pasted into the scene | Lighting disabled and shadow-only proof | Align ground planes and foot contact. Check one actual sun/key direction across actors and setting. |
| Edges have smears or arbitrary halos | Raw render and alpha/mask preview | Fix matte or antialiasing. Preserve clean edges at contact. Restrict manually added edge treatments to silhouette and useful overlaps. |
| Every surface is chrome-like or skin turns waxy | Greyscale and material sample | Match real game material response. Separate broad colour fields from one local specular accent. |
| Studs and walls dissolve into nondirectional noise | Default camera and 100% background | Use actual tile grid or authored trim. Simplify distance in scene and keep the perspective plane coherent. |
| Lettering looks misshapen, numbers are false or arrows point nowhere | Type layer and small proof | Typeset and verify currency/suffix against the actual build. Draw arrows manually, from source to target. |
| Too much bloom, sparks or fog on eyes, arms or prize | Layers off and 96 px proof | Tighten effects with masks and shift glow behind the focal silhouette. Expose actual form. |
| Viewer reads generic character portrait | Flat silhouette quick glance | Show a clear grab, escape or reveal. Add one directional gesture and reposition the reward. |

## Hard review gates

1. Verify all characters and featured props match corresponding in-game assets. Save raw render, side pose and final. Both hands, leg count, feet, equipment and contact points should survive zoom. Any structural mismatch holds the art for repair.
2. The hero, object and primary verb must read at the intended small size, in colour and grayscale. The scene must still read with subtitle and aura hidden.
3. Verify floor lines and shadows agree. Compare neck, shoulders and carried-item support against gameplay evidence. A visually plausible sticker or flare cannot authorise a geometry mismatch.
4. Use real small previews, and ask someone who has not seen the task what happened. Record what they said in plain terms. Missing or mistaken action is a reason to revise pose or camera. See [[Thumbnail proof sheet and release review]].

Return to Blender or Studio for structural fixes. Grade and cut the same render once the asset and pose pass. This keeps correction from adding new defects.
