import sys; sys.path.insert(0, '../english-poems'); from bau import run
ALBUM = 'English Poems – Album 12: Dust and Diesel – Prairie Poems, Modern Sounds'
TEXT = '''Fünfzehn Gedichte aus Prärie, Wüste und Viehland.

Ein singender Revolverheld am Wassergraben, ein Kojote als Bettelmönch, Gewissensbisse im leeren Gebirge und ein Mond wie ein Wasserfass. Dazu Outlaw-Country, Southern Rock, Desert Blues, Americana, Stoner Rock und Spaghetti-Western.

Jedes Lied macht eine Stelle des Gedichts zum Refrain; der Wortlaut ist unverändert.

Alle Texte sind gemeinfrei: Die Verfasser sind seit mehr als 70 Jahren tot (§ 64 UrhG), alle Gedichte erschienen vor 1931 (auch in den USA frei). Wortlaut nach Projekt Gutenberg. Musik neu mit Suno erzeugt, keine bestehende Vertonung verwendet.'''
LX = '„Songs of the Cattle Trail and Cow Camp“, New York 1919'
UN = '„Modern American Poetry“, New York 1921'
L = [
('Spanish Johnny', 'Willa Cather', '„April Twilights, and Other Poems“, New York 1923', '64318:1267', 24, 'm', 'Outlaw-Country',
 'outlaw country, 94 BPM, dusty acoustic guitar, mandolin, walking bass, pedal steel, weathered deep male vocal, campfire storytelling, 1970s', 'EDM, rap, pop, metal',
 'C1-4 V5-8 V9-12 V13-16 C1-4 I V17-20 B21-24 F1-4', 'Ein staubiger Outlaw-Country-Song auf einen Killer mit Mandoline.',
 'Spanish Johnny flucht mit Männern und singt für Kinder. Er hat viele getötet und wird gehängt; in der Nacht davor singt er noch einmal zu seiner Mandoline.', 'Outlaw-Country mit Mandoline und Pedal-Steel.'),
('The Cattle Country', 'E. Pauline Johnson (Tekahionwake)', '„Flint and Feather“, Toronto 1917', '5625:3623', 24, 'f', 'Country-Rock',
 'driving country rock, 132 BPM, galloping drums, twin electric guitars, slide guitar, thunderous toms, strong soaring female vocal, wide open plains', 'EDM, rap, ambient, jazz',
 'V1-4 V5-8 C21-24 V9-12 V13-16 C21-24 I B17-20 F21-24', 'Ein galoppierender Country-Rock-Song auf eine Stampede in Alberta.',
 'Ein Kojote schreit, zwanzigtausend Rinder rasen los, die Lassos kreisen im Dunkeln. Am Morgen liegt warmes Licht über den Vorbergen der Rockies.', 'Country-Rock mit Slide-Gitarre und Galopptrommeln.'),
('The Vigilantes', 'Margaret Ashmun', LX, '21723:3685', 29, 'm', 'Spaghetti-Western-Rock',
 'spaghetti western rock, 120 BPM, twangy baritone guitar, whip cracks, church bell, whistling, trumpet, ominous male choir, grim male vocal', 'EDM, happy pop, rap, jazz',
 'C1-4 V5-11 V12-18 C1-4 I B19-25 F26-29', 'Ein grimmiger Spaghetti-Western-Song auf Männer, die sich selbst für das Gesetz halten.',
 'Mondlicht auf Schnee, Hufschlag, ein kurzer Halt. Die Bürgerwehr nennt sich Wirbelwind und Gerechtigkeit, doch die bleichen Gesichter verraten ihre Zweifel.', 'Spaghetti-Western-Rock mit Glocke, Pfeifen und Männerchor.'),
('Our Lady of Mirage', 'Sharlot M. Hall', '„Cactus and Pine“, Boston 1911', '69555:2077', 16, 'f', 'Desert-Dream-Pop',
 'desert dream pop, 86 BPM, shimmering reverb guitars, pedal steel swells, soft toms, hazy heat, ethereal female vocal, slow hypnotic groove', 'metal, rap, EDM drops, punk',
 'V1-4 V5-8 C13-16 V9-12 I F13-16', 'Ein flirrender Dream-Pop-Song auf die Göttin der Luftspiegelung.',
 'Sie webt Städte, Meere und Gärten in den Wüstensand. Alles, was das Leben verbannt und die Liebe verpasst hat, trifft sich in ihrer Vision.', 'Dream-Pop mit Pedal-Steel und viel Hall.'),
('Sweetgrass Range', 'Edwin Ford Piper', UN, '58992:5755', 20, 'm', 'Americana',
 'americana folk, 104 BPM, train beat snare, fingerpicked guitar, harmonica, fiddle, warm plainspoken male vocal, bittersweet, dusk by the river', 'EDM, metal, rap, brass',
 'V1-4 V5-8 C9-12 I V13-16 B17-20 F9-12', 'Ein bittersüßer Americana-Song auf einen Cowboy, der sein Pony nicht verkauft.',
 'Verkauf mir dein Pony, sagt einer. Dann kannst du mich gleich begraben, sagt der Cowboy, im grünen Mariengras, wo man den Fluss hört. Und reitet singend davon.', 'Americana mit Mundharmonika und Train-Beat.'),
('What the Miner in the Desert Said', 'Vachel Lindsay', '„The Congo, and Other Poems“, New York 1914', '1021:3189', 12, 'm', 'Desert Blues',
 'raw desert blues, 78 BPM, resonator slide guitar, foot stomps, hand drum, parched gritty male vocal, cracked amp, heat and thirst', 'EDM, pop, happy, orchestral',
 'C1-4 V5-8 C1-4 I V9-12 F1-4', 'Ein ausgedörrter Desert-Blues auf den Mond als Wasserfass.',
 'Verdurstend sieht ein Goldsucher den Mond an: ein Fass mit Messingreifen, voll mit Wasser. Wenn er nur hinaufkäme, müsste er nicht im Sand sterben.', 'Desert Blues mit Slide-Gitarre und Fußstampfen.'),
('Night in Arizona', 'Sara Teasdale', '„Rivers to the Sea“, New York 1915', '596:1794', 12, 'f', 'Ambient-Country',
 'ambient country, 68 BPM, slow pedal steel, soft piano, distant coyotes, wide night reverb, fragile female vocal, huge starry sky', 'metal, rap, EDM, brass',
 'V1-4 C5-8 V9-12 C5-8 I V1-4 F5-8', 'Ein stiller Ambient-Country-Song auf Sterne, die zu schwer für den Himmel sind.',
 'Der Mond verglüht wie Kohle, Kojoten bellen in den Bergen. Eine Frau steht am dunklen Fenster und weint wie ein Kind.', 'Ambient-Country mit Pedal-Steel und Klavier.'),
('A Cowboy Alone with His Conscience', 'James Barton Adams', LX, '21723:4468', 32, 'm', 'Country-Gospel',
 'country gospel, 82 BPM, upright piano, acoustic guitar, hammond organ, slow swing, humble cracked male vocal, backing gospel quartet on the refrain', 'EDM, metal, rap, synth',
 'V1-4 C5-8 V9-12 V13-16 C5-8 I V17-24 B25-32 F5-8', 'Ein demütiger Country-Gospel-Song auf Gewissensbisse mitten im Nirgendwo.',
 'Allein im Gebirge wird es dem Cowboy unheimlich: Jeder Hase huscht wie ein Stück Stille davon. Da melden sich Mutters Gebet und alle alten Sünden.', 'Country-Gospel mit Klavier, Orgel und Männerquartett.'),
('Rain in the Desert', 'John Gould Fletcher', '„The New Poetry: An Anthology“, New York 1920', '65807:4863', 18, 'm', 'Psychedelic Rock',
 'psychedelic desert rock, 96 BPM, droning fuzz guitar, rattles, rolling floor toms, storm building to a roaring climax, trance-like male vocal, late 1960s', 'pop, country ballad, EDM, rap',
 'V1-3 V4-6 V7-9 C14-17 I B10-13 F14-17', 'Ein rasselnder Psychedelic-Rock-Song auf den Regen, der über die Mesa tanzt.',
 'Der Tafelberg ist ein Tempel, in dem die alten Priester schlafen. Sie riechen den Regen zuerst, dann umtanzen Schauer die Mesa wie silberne Tänzer.', 'Psychedelic Rock mit Fuzz-Gitarre und Rasseln.', {'verbinde': [5]}),
('Coyote', 'Bret Harte', '„Complete Poetical Works“, Boston 1902', '2507:6458', 16, 'm', 'Alternative Country',
 'alternative country, 110 BPM, loping shuffle, banjo, tremolo guitar, upright bass, wry friendly male vocal, dusty roadside charm', 'EDM, metal, rap, orchestral',
 'V1-4 C5-8 V9-12 C5-8 I V13-16 F5-8', 'Ein lässig hinkender Alt-Country-Song auf einen vierbeinigen Bettelmönch.',
 'Ein Kojote schleicht ums Haus, halb frech, halb scheu. Selbst der Hund verleugnet den Verwandten; der Dichter gibt ihm lieber ein Almosen.', 'Alternative Country mit Banjo und Schaukelrhythmus.'),
('The Gift of Water', 'Hamlin Garland', '„The Trail of the Goldseekers“, New York 1899', '28551:1072', 11, 'm', 'Desert-Folk',
 'minimal desert folk, 72 BPM, nylon guitar, frame drum, low hum of voices, dry wind, calm respectful male vocal, wide silence', 'EDM, metal, rap, brass',
 'V1-3 V4-7 C8-11 I V1-3 V4-7 F8-11', 'Ein wortkarger Desert-Folk-Song auf zwei Fremde und die Frage nach Wasser.',
 'Zwei Reiter treffen sich im trockenen Gras. Ein Finger an der Lippe genügt, der Navajo zeigt die Meilen bis zur Quelle, und beide sind Brüder.', 'Desert-Folk mit Nylongitarre und Rahmentrommel.'),
('The Desert', 'Henry Herbert Knibbs', LX, '21723:3522', 36, 'm', 'Southern Gothic Rock',
 'southern gothic rock, 88 BPM, swampy slide guitar, tense bass, rattling percussion, half spoken half sung gravelly male vocal, feverish, thunder break near the end', 'pop, EDM, happy, jazz',
 'V1-4 C5-8 V9-12 V13-16 C5-8 I V17-20 B21-24 O25-28', 'Ein fiebriger Southern-Gothic-Song auf ein Gespräch mit einem Kojoten.',
 'Am leeren Wasserloch erzählt ein Kojote dem Verdurstenden vom Ende eines anderen Reiters. Dann ist es der eigene Name im Sand, und es beginnt zu regnen.', 'Southern Gothic Rock mit Slide-Gitarre und Gewitter.', {'verbinde': [2, 7, 8, 12, 16, 20, 26, 28]}),
('Prairie', 'Virna Sheard', '„The Miracle, and Other Poems“, Toronto 1913', '10750:1219', 20, 'f', 'Winter-Folk',
 'indie folk waltz, 3/4, 90 BPM, acoustic guitar, cello, soft bells, crackling hearth, tender hopeful female vocal, snow falling outside', 'EDM, metal, rap, brass',
 'V1-4 V5-8 C13-16 V9-12 I B17-20 F13-16', 'Ein warmer Folk-Walzer auf ein Licht im Fenster mitten im Schnee.',
 'Wo gestern Weizen wogte, liegt ein weißes Meer, und nur ein Wolf läuft vorbei. Sie zündet Feuer und Lampe an, damit er heimfindet.', 'Indie-Folk-Walzer mit Cello und Glöckchen.'),
('A Nevada Desert', 'Charlotte Perkins Gilman', '„In This Our World“, Boston 1898', '60481:2735', 10, 'f', 'Stoner Rock',
 'stoner rock, 74 BPM, massive fuzz riffs, slow heavy drums, scorched feedback, defiant powerful female vocal, endless alkali flat', 'pop, happy, EDM, acoustic',
 'V1-5 C6-10 I V1-5 F6-10', 'Ein glühender Stoner-Rock-Song auf die hässlichste Ebene Amerikas.',
 'Weiß wie Schimmel, haarig von Beifuß, verbrannt vom Hohn des Himmels: Die Wüste brennt mürrisch zurück. Kein Trost, nur Dampf und tote Schilfhalme.', 'Stoner Rock mit Fuzz-Riffs und kraftvoller Frauenstimme.'),
('Sunrise', 'Charles Erskine Scott Wood', UN, '58992:3204', 16, 'm', 'Post-Country',
 'cinematic post-country, 92 BPM, slow building electric guitars, brushed drums growing to full band, birdsong, whip-like snare, awed male vocal, golden dawn', 'EDM, rap, metal, dark',
 'V1-5 V6-8 C9-13 I B14-15 F9-13', 'Ein aufblühender Song auf den Tag, der über der Wüste tanzt.',
 'Der Kojote schleicht heim, Raben setzen ihre schwarzen Segel, Wildpferde kehren zurück. Dann trippelt die Morgenröte als Tänzerin den Berg herab.', 'Post-Country, das vom Flüstern zur vollen Band wächst.', {'verbinde': [8]}),
]
run(12, ALBUM, TEXT, L, __file__)
