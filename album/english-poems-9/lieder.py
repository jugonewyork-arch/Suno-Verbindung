import sys; sys.path.insert(0, '../english-poems'); from bau import run
ALBUM = 'English Poems – Album 9: Her Own Voice – Forgotten Women Poets, Modern Sounds'
TEXT = '''Fünfzehn Dichterinnen, fünfzehn Gedichte: Frauen, die zwischen 1889 und 1927 veröffentlichten und in den Lesebüchern meist fehlen.

Eine ballt allein in London die Fäuste, eine erstickt im ordentlichen Haushalt, eine vererbt nur Rauchringe und Erinnerungen. Dazwischen reiten, lieben, zweifeln und lachen sie. Die Musik gibt ihnen moderne Stimmen: Riot Grrrl, Art-Pop, R&B, Electroclash, Folk und Gospel House.

Jedes Lied macht eine Stelle des Gedichts zum Refrain; der Wortlaut ist unverändert.

Alle Texte sind gemeinfrei: Die Verfasserinnen sind seit mehr als 70 Jahren tot (§ 64 UrhG), alle Gedichte erschienen vor 1931 (auch in den USA frei). Wortlaut nach Projekt Gutenberg. Musik neu mit Suno erzeugt, keine bestehende Vertonung verwendet.'''
LB = '„The Little Book of Modern Verse“, Boston 1913'
SB = '„The Second Book of Modern Verse“, Boston 1919'
L = [
('The Woman Alone', 'Stella Benson', '„Twenty“, London 1918', '12643:471', 24, 'f', 'Riot Grrrl',
 'riot grrrl punk, 168 BPM, distorted buzzsaw guitars, pounding toms, snarling defiant female vocal, shouted gang chorus, raw 1990s basement recording', 'ballad, EDM, orchestral, jazz',
 'V1-4 V5-8 C17-20 V9-12 V13-16 C17-20 I B21-24 F17-20', 'Ein wütender Riot-Grrrl-Song auf die Lust, allein und unversöhnlich zu sein.',
 'Mit geballten Fäusten sitzt eine Frau über den braunen Straßen Londons. Ihr könnt verwunden und töten, sagt sie, wir lächeln und verbinden unsere Narben.', 'Riot Grrrl mit Sägegitarren und Gruppenrufen.'),
('Nameless Pain', 'Elizabeth Stoddard', '„Poems“, Boston 1895', '12391:811', 20, 'f', 'Art-Pop',
 'dramatic art pop, 104 BPM, ticking clock percussion, prepared piano, swelling strings, restrained then soaring theatrical female vocal, uneasy domestic tension', 'metal, country, reggae, trap',
 'C1-4 V5-8 V9-12 C1-4 I V13-18 F19-20,1-4', 'Ein unruhiger Art-Pop-Song auf eine Frau, die glücklich sein müsste.',
 'Ehemann, Kind, stilles Haus: Was fehlt noch? Stoddard beschreibt die Leere zwischen gleichförmigen Tagen, lange bevor es dafür ein Wort gab.', 'Art-Pop, in dem eine Uhr tickt und die Streicher drängen.'),
('The Solitary', 'Sara Teasdale', '„Dark of the Moon“, New York 1926', '69866:950', 12, 'f', 'Alternative R&B',
 'alternative R&B, 78 BPM, deep sub bass, crisp minimal trap drums, warm rhodes, stacked harmonies, calm confident female vocal, self-assured, night air', 'rock, country, folk, choir',
 'V1-4 V5-8 C9-12 I V1-4 F9-12', 'Ein selbstbewusster R&B-Song auf eine Frau, die sich selbst genügt.',
 'Mit den Jahren ist das Herz reich geworden. Sollen die anderen glauben, sie würden gebraucht: Eine Blume und ein Stein kommen auch allein zurecht.', 'Alternative R&B mit tiefem Bass und gestapelten Stimmen.'),
('She Walketh Veiled and Sleeping', 'Charlotte Perkins Gilman', '„In This Our World“, Boston 1893', '60481:4226', 9, 'f', 'Cinematic Pop',
 'cinematic dark pop, 72 BPM building to huge, tribal drums, low choir, deep synth bass, slow rising strings, powerful female vocal awakening, epic climax', 'country, reggae, jazz, lo-fi',
 'V1-5 P6-7 C8-9 I V1-5 P6-7 F8-9,6-7,8-9', 'Ein mächtig anwachsender Cinematic-Pop-Song auf eine Kraft, die noch schläft.',
 'Verschleiert geht sie und weiß nichts von ihrer Macht. Aber die Stunde kommt näher: Neun Zeilen, die wie ein Versprechen an alle Frauen klingen.', 'Cinematic Pop, der leise beginnt und zum Trommelsturm wächst.'),
('The Arabian Shawl', 'Katherine Mansfield', '„Poems“, London 1923', '59276:563', 16, 'f', 'Trip-Hop',
 'seductive trip-hop, 80 BPM, smoky bass, dusty breakbeat, muted trumpet, vinyl crackle, whispered intimate female vocal, dark staircase, 1990s', 'metal, country, EDM drops, happy',
 'V1-4 C5-8 V9-12 I B13-16 F5-8', 'Ein geheimnisvoller Trip-Hop-Song auf ein Tuch, das alles wieder wachruft.',
 'Es ist kalt, sagt er, nimm den alten Schal. Da steht die gemeinsame Vergangenheit im dunklen Treppenhaus, und beide tun, als hätten sie sich nie gekannt.', 'Trip-Hop mit gedämpfter Trompete und geflüsterten Zeilen.'),
('The Magic Ring', 'E. Nesbit', '„Many Voices“, London 1922', '1924:1034', 24, 'f', 'Electroclash',
 'dark electroclash, 124 BPM, buzzing analog synth bass, tight drum machine, icy pads, urgent breathy female vocal, nightclub tension, 2000s', 'folk, country, acoustic, choir',
 'V1-4 V5-8 C9-12 V13-16 I V17-20 B21-24 F9-12', 'Ein brennender Electroclash-Song auf eine Liebe ohne Trauschein.',
 'Deine Hand ist Feuer, aber geh weg: Wir sind nicht verheiratet. Am Ende warnt Nesbit bitter, dass gerade der Ring das Wunder gewöhnlich macht.', 'Electroclash mit knarzendem Bass und kühlen Flächen.'),
('Elaine', 'Edna St. Vincent Millay', '„Second April“, New York 1921', '1247:956', 20, 'f', 'Chamber Pop',
 'melancholic chamber pop, 88 BPM, cello, harp, soft piano, brushed drums, still lake reverb, gentle pleading female vocal, delicate', 'metal, trap, EDM, brass',
 'C1-4 V5-8 V9-12 C1-4 I V13-16 V17-20 F1-4', 'Ein zarter Chamber-Pop-Song auf Elaine, die auf Lancelot wartet.',
 'Komm wieder nach Astolat, ich verlange nichts, du wirst mich nicht einmal bemerken. Millay lässt die Lilienjungfrau der Artussage selbst sprechen.', 'Chamber Pop mit Cello, Harfe und viel Stille.'),
('The Hawthorn Tree', 'Willa Cather', '„April Twilights and Other Poems“, New York 1923', '64318:310', 18, 'f', 'Dream-Folk',
 'dreamy indie folk, 92 BPM, fingerpicked guitar, shimmering tremolo, soft hand drums, night birds, close secretive female vocal, layered harmonies, starlit', 'metal, rap, EDM, brass',
 'V1-6 V7-12 I C13-18 V1-6 F13-18', 'Ein schimmernder Dream-Folk-Song auf ein Treffen unter dem Weißdorn.',
 'Im Frühling, bei Nacht, bei Sternenlicht kam er. Fragt mich, was die Vögel sangen, sagt sie, nur nicht, was er zu mir sagte.', 'Dream-Folk mit gezupfter Gitarre und Nachtvögeln.'),
('Testament', 'Elizabeth Bibesco', '„Poems“, New York 1927', '79624:392', 18, 'f', 'Soul-Ballade',
 'slow soul ballad, 66 BPM, grand piano, warm organ, subtle strings, brushed drums, smoky vulnerable female vocal, late night, timeless', 'metal, EDM, rap, punk',
 'V1-3 V4-6 V7-9 C16-18 I V10-12 V13-15 F16-18', 'Eine rauchige Soul-Ballade auf ein Erbe aus lauter kleinen Dingen.',
 'Eine staubige Straße in Spanien, ein Lächeln an der Fensterscheibe, ein Ring aus Rauch: Das hinterlässt sie ihm. Was er ihr gab, heißt Ewigkeit.', 'Soul-Ballade mit Flügel und warmer Orgel.'),
('The House and the Road', 'Josephine Preston Peabody', LB, '1165:3322', 16, 'f', 'Indie-Folk',
 'upbeat stomp and clap indie folk, 116 BPM, banjo, acoustic guitar, kick drum, whistling, bright wandering female vocal, group harmonies, open road', 'metal, EDM, trap, dark',
 'C1-4 V5-8 V9-12 C1-4 I V13-16 F1-4', 'Ein fröhlich stampfender Indie-Folk-Song auf den Streit zwischen Haus und Straße.',
 'Die kleine Straße sagt: Geh. Das kleine Haus sagt: Bleib. Das Kind geht und versteht erst unterwegs, warum das Haus es halten wollte.', 'Indie-Folk mit Banjo, Klatschen und Pfeifen.'),
('Song (I Make My Shroud)', 'Adelaide Crapsey', SB, '1166:7691', 8, 'f', 'Ethereal Wave',
 'ethereal wave, 90 BPM, chorus guitars, distant drum machine, cathedral reverb, floating wordless vocals, delicate ghostly female vocal, 1980s gothic', 'country, rap, happy, brass',
 'C1-4 V5-8 I C1-4 V5-8 F1-4', 'Ein schwebender Ethereal-Wave-Song auf eine Frau, die heimlich ihr Totenhemd näht.',
 'In der Tür, wo der Flieder blüht, summt sie und näht. Niemand weiß es. Crapsey schrieb die acht Zeilen, als sie selbst todkrank war.', 'Ethereal Wave mit schimmernden Gitarren und Kathedralhall.'),
('A Winter Ride', 'Amy Lowell', '„A Dome of Many-Coloured Glass“, Boston 1912', '261:535', 12, 'f', 'Euphoric Electropop',
 'euphoric electropop, 132 BPM, galloping synth arpeggio, bright pads, driving drums, soaring exhilarated female vocal, big sky, sparkling winter air', 'sad, country, metal, jazz',
 'V1-4 P5-6 C11-12,5-6 I V7-10 F11-12,5-6', 'Ein galoppierender Electropop-Song auf einen Ritt durch den glitzernden Schnee.',
 'Wer kann die Freude am Reiten beschreiben? Weiße Felder, blaue Schatten, die Kraft des Pferdes, und für einen Augenblick ist sie eins mit der Erde.', 'Electropop, dessen Synthesizer wie Hufe trommeln.'),
('Winter Sleep', 'Edith M. Thomas', LB, '1165:7444', 16, 'f', 'Slowcore',
 'slowcore indie rock, 64 BPM, sparse electric guitar, deep reverb, slow heavy drums building to warm distortion, hushed female vocal, frost and longing', 'EDM, reggae, happy, rap',
 'V1-4 V5-8 I V9-12 C13-16 I F13-16', 'Ein langsam auftauender Slowcore-Song auf eine alte Frau, die vom Frühling träumt.',
 'Es muss Winter sein, denn sie träumt von Blumen. Sie muss alt sein, denn ihr Herz ist jung. Sie muss sterben, denn sie will nichts als leben.', 'Slowcore, der aus der Stille in warme Verzerrung wächst.'),
('The Songs of Summer', 'Mathilde Blind', '„The Ascent of Man“, London 1889', '39844:2600', 12, 'f', 'Post-Punk',
 'moody post-punk, 138 BPM, driving melodic bass, chorus guitar, knocking percussion, howling wind synth, haunted female vocal, 1980s, autumn rain', 'country, reggae, jazz, happy',
 'V1-4 C5-6 V7-10 C11-12 I V1-4 F5-6,11-12', 'Ein getriebener Post-Punk-Song auf den Wind, der ans Fenster klopft.',
 'Die Lieder des Sommers sind vorbei, die Nester schaukeln leer. Schlimmer ist, dass auf der Treppe niemand mehr kommt.', 'Post-Punk mit klopfendem Schlagwerk und melodischem Bass.'),
('Oh for the Wings of a Dove', 'A. Mary F. Robinson', '„Lyrics“, New York 1891', '77682:2384', 12, 'f', 'Gospel House',
 'uplifting gospel house, 122 BPM, piano house chords, four on the floor, handclaps, full gospel choir, ecstatic soaring female vocal, sunrise', 'metal, country, punk, sad',
 'C1-4 V5-8 C1-4 I B9-12 F1-4', 'Ein befreiender Gospel-House-Song auf den Wunsch, sich im Himmel aufzulösen.',
 'Flügel haben wie eine Taube, wie Regen ins große Meer fallen, von den Armen der Luft getragen werden. So leicht klang Sehnsucht selten.', 'Gospel House mit Klavierakkorden, Klatschen und Chor.'),
]
run(9, ALBUM, TEXT, L, __file__)
