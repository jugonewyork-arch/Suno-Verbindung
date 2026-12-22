"""Fertige Anweisungen für Muse Video 2, Zeiten aus der Liedanalyse. Aufruf: python3 prompts.py -> prompts.json"""
import json, pathlib
START = ('Sound: the reference audio plays whole and unchanged from the first frame to the last; it is the only sound, with no extra speech or added sound effects. '
 'The song is German. ONLY the man sings the lead (clear high tenor), with accurate, natural lip-sync to the exact German words quoted below, and he takes breaths in the pauses. '
 'The woman NEVER sings, her mouth stays closed in every shot. In lines marked CHOIR, background people, small and out of focus, softly sing along; in lines marked SOLO they keep their mouths closed. '
 'The man (first reference image) wears a tailored dark charcoal-navy wool winter coat over a knit sweater with a burgundy scarf. The woman (second reference image) wears a classic forest-green wool winter coat with a warm cream knit scarf.')
END = ('Cinematic 9:16 vertical live-action music video, deep blue winter night, warm golden lantern light, gentle falling snow, slow smooth camera and calm movements on a steady 73 bpm pulse, '
 'minimal cuts, cuts only in the singing pauses, natural expressive faces, photorealistic. No text, no logos.')
CLIPS = {
1: (21.6, 47.3, 26, 'Setting: the snowy historic town square with the tall Christmas tree from the third reference image; a few townspeople stand softly blurred at the edge.', [
 '0:00.3-0:03.2 (CHOIR): medium close-up of both faces, one lantern flares up between them, golden light spreads over them. From the very first moment he sings "Mache dich auf, werde licht!", long held note on "auf" from 0:01.2 to 0:02.3.',
 '0:03.9-0:11.4 (SOLO): slow push-in on him, she looks at him with love. He sings "Denn dein Licht kommt, und die Herrlichkeit des Herrn geht auf über dir", long held note on "auf" from 0:09.0 to 0:10.6.',
 '0:11.4-0:13.7 (music only, all mouths closed): the lights of the windows and the tree behind them go out one after another, only the lantern still glows.',
 '0:13.7-0:18.4 (SOLO, quiet and grave): in the dark, close on his face lit by the lantern, he sings "Denn siehe, Finsternis bedeckt das Erdreich und Dunkel die Völker".',
 '0:18.8-0:24.4 (rising, CHOIR from 0:21): a bright star rises above the roofs, both look up in wonder, he sings with growing joy "aber über dir geht auf der Herr, und seine Herrlichkeit erscheint über dir".',
 '0:24.4-0:26.0 (music only, all mouths closed): they smile at each other under the star.']),
2: (47.3, 70.2, 23, 'Setting: a narrow snowy old-town lane with timbered houses under one bright star.', [
 '0:00-0:01.3 (music only, all mouths closed): the couple walks toward the camera, he carries the glowing lantern.',
 '0:01.3-0:07.5 (SOLO): tracking shot in front of them, neighbours open their doors and light small lanterns. He sings "Und die Heiden werden in deinem Lichte wandeln und die Könige im Glanz, der über dir aufgeht".',
 '0:07.8-0:10.7 (SOLO): he raises his free hand and his eyes to the star, she follows his gaze. He sings "Hebe deine Augen auf und siehe umher".',
 '0:11.1-0:13.9 (CHOIR): the camera rises and glides back, a long line of people with lanterns fills the lane. He sings "Diese alle versammelt kommen zu dir".',
 '0:14.3-0:17.7 (SOLO): back to him in medium shot, a father with a boy joins them. He sings "Deine Söhne werden von ferne kommen", held note on "kommen" to 0:17.7.',
 '0:18.1-0:21.2 (CHOIR): a mother carries a small warmly dressed girl on her arm, the woman smiles at the child. He sings "und deine Töchter auf dem Arme hergetragen werden".',
 '0:21.2-0:23.0 (music only, all mouths closed): all walk on together with their lanterns.']),
3: (70.2, 96.2, 26, 'Setting: a snowy hilltop above a wide moonlit valley under one bright star.', [
 '0:00-0:01.7 (music only, all mouths closed): the couple reaches the hilltop, light wind in their hair and scarves.',
 '0:01.7-0:07.4 (SOLO, joyful): medium close-up, his hand on his heart, she looks at him with love. He sings "Dann wirst du deine Lust sehen und ausbrechen, und dein Herz wird sich wundern und ausbreiten".',
 '0:07.4-0:13.3 (SOLO): the camera circles them slowly and reveals the wide valley. He sings "wenn sich die Menge am Meer zu dir bekehrt und die Macht der Heiden zu dir kommt".',
 '0:14.1-0:19.7 (CHOIR): wide shot, a stately caravan of camels with three richly robed kings comes through the snow in the starlight; the couple in the foreground, he turns to the camera and sings "Denn die Menge der Kamele wird dich bedecken, die jungen Kamele aus Midian und Epha".',
 '0:20.1-0:25.8 (CHOIR, strong): the kings pass close behind the couple with a golden chest and a softly smoking incense vessel. He sings "Sie werden aus Saba alle kommen, Gold und Weihrauch bringen und des Herrn Lob verkündigen".']),
4: (96.2, 125.8, 30, 'Setting: a wide snowy pasture at night with a small flock of sheep and one simple wooden stable under the bright star; people with lanterns stand far back at the edge.', [
 '0:00.2-0:06.4 (SOLO): the sheep gather around the couple, he holds a white lamb in his arms, she strokes it. He sings "Alle Herden in Kedar sollen zu dir versammelt werden, und die Böcke Nebajoths sollen dir dienen".',
 '0:06.4-0:10.8 (SOLO): slow push-in on him. He sings "Sie sollen als ein angenehmes Opfer auf meinen Altar kommen".',
 '0:11.0-0:14.3 (CHOIR): behind them the wooden stable begins to glow with warm golden light. He sings "denn ich will das Haus meiner Herrlichkeit zieren".',
 '0:14.3-0:21.0 (music only, all mouths closed): the lamb is back with the flock, the couple walks hand in hand toward the glowing stable, seen from behind.',
 '0:21.0-0:25.7 (CHOIR, high and bright): white doves fly up in front of the golden stable, she points at them. He sings in three short lines with a breath between them: "Wer sind die," (0:21.0-0:22.1) "welche fliegen" (0:22.8-0:23.9) "wie die Wolken" (0:24.6-0:25.7).',
 '0:26.0-0:29.1 (CHOIR): medium shot of both, he looks after the doves and sings "und wie die Tauben zu ihren Fenstern", then he closes his mouth and smiles.']),
5: (125.8, 139.8, 14, 'Setting: directly in front of the glowing wooden stable from the third reference image, many people with lanterns behind the couple, one bright star above.', [
 '0:00.4-0:03.4 (CHOIR, triumphant): medium shot, he sings radiantly to the camera "Mache dich auf, werde licht!", long held note on "auf" from 0:01.2 to 0:02.3; she stands close beside him and holds the lantern.',
 '0:03.9-0:08.3: the camera slowly begins to rise, he sings "Denn dein Licht kommt, und die Herrlichkeit des Herrn".',
 '0:08.7-0:11.6 (CHOIR): he puts his arm around her and sings with long held notes "geht auf über dir", "auf" until 0:10.3, "über" until 0:11.1.',
 '0:11.6-0:14.0 (music only, all mouths closed): they embrace, the camera rises toward the star and the whole snowy valley shines with hundreds of lanterns.']),
}
if __name__ == '__main__':
    out = []
    for n, (a, b, d, ort, teile) in CLIPS.items():
        assert -0.01 < d - (b - a) < 1.0, n
        out.append(dict(clip=n, lied_von=a, lied_bis=b, duration=d, model='muse_video_2_0', aspect_ratio='9:16', prompt='\n'.join([START, ort, *teile, END])))
    pathlib.Path(__file__).with_name('prompts.json').write_text(json.dumps(out, ensure_ascii=False, indent=1))
    print([(o['clip'], o['duration'], len(o['prompt'])) for o in out], sum(o['duration'] for o in out))
