# Prompt contract and correction prompts

Use this before handing a single asset or scene to an AI builder. It turns the reference notes into a concrete job. The builder must inspect the live project and the actual images; this note is not a substitute for them. Start with [[00 - Start here]] to find the task-specific build notes. For a whole playable game, use [[10 - One-shot build brief]].

## Source order and scope

1. The user's current request and corrections define the outcome.
2. The target project's live hierarchy, existing rigs, scale, behaviour and constraints define what can be changed safely.
3. The attached or linked reference images define visible art direction. Say which feature of each image matters; do not copy another game's asset or infer hidden geometry from a screenshot.
4. Vault recipes guide construction and review. Prototype numbers and historical reference observations are not facts about the current game.

If sources conflict, identify the exact conflict and follow the latest explicit user direction. For missing evidence, inspect the project or label that check blocked. Do not fill missing visual facts with confident guesses.

## Fill this card before asking for a build

| Field | Write an actual value |
| --- | --- |
| Outcome | One sentence describing the player-visible result |
| Target | Game/place, branch or file, exact existing instance and normal game entry point |
| Allowed edits | Asset, scene, scripts and behaviour in scope; existing anchors and contracts to preserve |
| References | Exact image or frame links, dates if known, and 1–2 features to borrow from each |
| Original choices | Specific silhouette, proportions, material blocks, face/gesture, landmark or motif |
| Scale and context | Avatar/rig, pen or lane dimensions measured in the target place, gameplay camera and minimum viewport |
| Failure examples | 3–5 concrete defects to avoid, preferably from prior rejected work |
| Deliverables | Editable source, export, imported instance, captures and relevant working states |
| Checkpoints | Blockout proof, corrected final proof, in-game proof; the user may request an earlier review |
| Acceptance | Observable pass/fail conditions at the intended scale, including one normal interaction |
| Unknowns | Things to inspect before implementing; explicitly mark truly unavailable checks |

A brief with “make it high quality” but no concrete visual target, scale or pass conditions is incomplete. Prefer one excellent asset and its in-game check over a batch of unreviewed variants.

## Paste-ready task prompt

> **Outcome:** [one concrete player-visible outcome].
>
> **Target and scope:** Work in [exact place/project/branch]. Inspect [exact existing instances/files] before editing. Change [bounded list]. Preserve [specific gameplay anchors, rig identity, scale, behaviours]. Use the normal entry point [path/action]. Do not publish.
>
> **References:** Open [exact images/frames] at full size. Borrow [specific shape/composition/material traits] from each. Create original [signature choices]. State observed facts separately from guesses.
>
> **Visual constraints:** At [camera, avatar scale and minimum viewport], the silhouette must show [large forms], with [material/value hierarchy]. [Feature] must be visible from [front/side/three-quarter or action view]. Avoid [prior defects in observable terms].
>
> **Build sequence:** First inspect and report target hierarchy, dimensions and relevant existing assets. Make [one blockout or storyboard] and capture [named view]. Correct proportions/composition before small detail. Build [asset and states]. Import into the target project, test [normal action], then capture the same views at game scale. For structural errors, repair the source model or scene and recapture; do not conceal them with effects or post-processing.
>
> **Acceptance:** [3–6 measurable checks]. Provide [source/export paths, raw screenshots, small previews, test result and before/after correction]. Label each check passed, failed or not run with evidence. Stop only when the requested checks pass; report an access blocker precisely if one cannot be run.

Do not paste the entire vault into the builder's context. Link the task card, 2–4 directly relevant notes, and the actual images. Ask the builder to summarize the constraints in its own words before construction so a mistaken interpretation is visible early. This is a checkpoint, not a request for permission to continue.

## Worked prompt: one Steal a Character 3D character

> Build one original **Frost Warden** character model for the existing Steal a Character place [fill exact place/branch]. Inspect the existing Frost Warden instance, player rig, carry attachment and pen cell first. Use the approved front/side/rear reference sheet [link] and the actual in-game avatar for scale. Preserve the character's identity and the game's carry and walking contracts; replace only the model elements named in the task card. Do not publish.
>
> Before detailed modelling, show an unlit front, side and three-quarter blockout beside the avatar, plus a flat silhouette at normal pen-camera distance and 96 px. Match the sheet's head, torso, arm and leg ratios across views. Identify one dominant armour or head silhouette and one quieter side. Model raised clothing/armour as attached volume, not a flat decal. Keep face features on the correct plane and distinct from highlights. Use broad cold material blocks and local accent light; do not use glow to define anatomy.
>
> Save the editable Blender file and export an import-ready model with named moving pieces, pivot/origin and attachment anchors. Import into the development place. Capture idle, walk and carried views at normal gameplay camera, a side view of both hands supporting the carried model, and a full-pen view with other characters. Reject floating armour, stretched limbs, shifted face, ground penetration, hand intersections and unreadable silhouette. Correct the earliest failing layer, then recapture the same camera. Return source and export paths, mesh/texture summary, raw Studio evidence, pass/fail checks and remaining limitations.

Replace Frost Warden and its reference with the actual assigned character. Do not claim a rig or animation works from a still render.

## Worked prompt: one generated Steal a Character thumbnail

> Create one **AI-generated 16:9 Crystal Escape thumbnail**, optionally guided by a Blender render for exact geometry and grip. Use the actual `ThumbnailPlayerRig`, Frost Warden, Ibex and Crystal zone reference images from [place/source links]. The Studio screenshots establish identity and game facts; do not deliver a raw Studio screenshot as the finished artwork.
>
> Depict the runner moving right with room ahead, holding Frost Warden with both hands at believable contact points. Put Ibex on the left and keep all three silhouettes separate at 320 × 180. Use a low three-quarter camera, bright clean toy-like Roblox materials, readable studs, one coherent shadow direction and controlled accents. Keep the exact face, clothing, proportions and signature parts from the references; do not invent limbs, weapons, accessories or gameplay abilities.
>
> Generate [3–4] compositions, inspect full-size anatomy and small proofs, and reject distorted hands, hovering carried weight, merged faces, waxy materials or overprocessed glow. If grip repeatedly fails, pose the character and carry in Blender and use the render, mask or depth to guide the next AI edit. Return the selected final, prompt and source references, small proof, rejected variants with reasons and an honest list of unverified game details. Label it proposed until reviewed.

For icons, write a separate square composition rather than cropping the wide shot. Never call the Studio captures the final deliverable. Follow [[Thumbnail storyboard and render workflow]] and [[Discovery art defect checklist]].

## Corrective prompt after a failed proof

> The current [raw capture or file] fails [one observable criterion]. At [camera/scale], [specific part] is [measured or clearly described difference]. The approved reference shows [relevant shape or relationship]. Keep [working features and files]. Repair [blockout / rig / material / composition] in the editable source, then recapture [same view] and [one adjacent view]. Show old and new captures side by side and state whether the criterion now passes. Do not add decoration or begin another asset until this check passes.

Prefer one major correction per iteration. A prompt cannot guarantee quality by wording alone: retain failed outputs and score comparable builds with [[11 - Blind benchmark and scorecard]]. For a model, add the front/side/action checks in [[Model sheets, 3D clothing and rig checks]] and the import checks in [[Blender to Studio asset pipeline]].
