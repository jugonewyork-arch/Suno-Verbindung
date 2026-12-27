import sys; sys.path.insert(0, '../english-poems'); from bau import run
ALBUM = 'English Poems – Album 13: Monsoon Echo – Poems of India and the East, Modern Sounds'
TEXT = '''Fünfzehn Gedichte aus Indien, China und Japan oder über sie, acht davon von asiatischen Dichterinnen und Dichtern.

Fischer an der Koromandelküste, ein Trinkgelage mit dem Mond, ein weggelegter Seidenfächer, ein neuer Küchengott für Frau Sung und die Stimme des Windes, die Buddha hörte. Dazu Folktronica, Downtempo, City-Pop, Bhangra-Pop, Lo-Fi, Trip-Hop und Post-Rock.

Jedes Lied macht eine Stelle des Gedichts zum Refrain; der Wortlaut ist unverändert.

Alle Texte sind gemeinfrei: Die Verfasser sind seit mehr als 70 Jahren tot (§ 64 UrhG), alle Gedichte erschienen vor 1931 (auch in den USA frei). Wortlaut nach Projekt Gutenberg. Musik neu mit Suno erzeugt, keine bestehende Vertonung verwendet.'''
FF = '„Fir-Flower Tablets“, übersetzt von F. Ayscough und A. Lowell, Boston 1921'
UE = {'rolle': 'Übersetzerinnen', 'gest': '1925 und 1942'}
L = [
('Coromandel Fishers', 'Sarojini Naidu', '„The Golden Threshold“, London 1905', '680:429', 24, 'f', 'Folktronica',
 'indian folktronica, 116 BPM, tabla and dhol groove, bansuri flute, warm synth bass, handclaps, group shouts, bright soaring female vocal, sunrise over the sea', 'metal, country, sad, jazz',
 'V1-4 C9-12 V5-8 I F9-12', 'Ein treibender Folktronica-Song auf Fischer, die in den Morgen hinausfahren.',
 'Die Fischer wecken einander, holen die Netze und schieben die Katamarane ins Meer. Süß ist der Schatten der Palmen, süßer der Kuss der Gischt.', 'Folktronica mit Tabla, Dhol und Bansuri-Flöte.', {'verbinde': list(range(1, 13))}),
('Ballade of a Toyokuni Colour-Print', 'William Ernest Henley', '„Poems“, London 1907', '1568:1771', 28, 'm', 'City-Pop',
 '1980s japanese city pop, 108 BPM, slap bass, glossy electric piano, brass stabs, funky guitar, koto accents, smooth nostalgic male vocal, neon evening', 'metal, folk, rap, lo-fi',
 'V1-8 C25-28 V9-16 C I B17-24 F25-28', 'Ein glänzender City-Pop-Song auf eine Liebe in einem früheren Leben.',
 'Vor einem japanischen Farbholzschnitt kommt dem Betrachter eine Erinnerung: Vielleicht war er einmal Samurai, Schauspieler oder Lastträger. Geliebt hat er sie jedenfalls.', 'City-Pop der Achtziger mit Slap-Bass und Koto.', {'ohne': '_Envoy_'}),
('A Caravan from China Comes', 'Richard Le Gallienne', '„The Little Book of Modern Verse“, Boston 1913', '1165:3742', 25, 'm', 'Desert House',
 'organic desert house, 118 BPM, oud riff, camel bells, frame drums, deep warm bass, hypnotic male vocal, silk road caravan at night', 'metal, country, punk, piano ballad',
 'C1-5 V6-10 V11-15 C1-5 I V16-20 B21-25 F1-5', 'Ein hypnotischer House-Song auf eine Karawane, die nach Moschus duftet.',
 'Nach Hafis: Meilenweit duftet die Luft, und der Kaufmann soll sagen, was er bringt. Es ist nur eine Locke einer Frau, schön wie der kleine Mond.', 'Organic House mit Oud, Rahmentrommeln und Kamelglocken.'),
('Valgovind’s Boat Song', 'Laurence Hope', '„India’s Love Lyrics“, New York 1902', '8197:417', 16, 'f', 'Bhangra-Pop',
 'bhangra pop, 104 BPM, dhol drums, tumbi riff, punchy synth bass, hand claps, joyful confident female vocal, big singalong hook, river festival', 'metal, sad, jazz, country',
 'V1-2 C3-4 V5-8 C9-10 I B11-14 F15-16,9-10', 'Ein übermütiger Bhangra-Pop-Song auf einen Bootsmann, der ins offene Meer will.',
 'Das Land ist voller Korn, doch er sehnt sich nach dem Meer, das tausend Schiffe lieben und das doch immer jung bleibt. Fluss, nimm mein Boot!', 'Bhangra-Pop mit Dhol, Tumbi und Synth-Bass.'),
('Drinking Alone in the Moonlight', 'Li T’ai-po', FF, '48222:3236', 14, 'm', 'Lo-Fi',
 'lo-fi jazz hop, 78 BPM, dusty drums, guzheng plucks, mellow rhodes, vinyl crackle, tipsy relaxed male vocal, late night garden, moonlight', 'metal, EDM, country, orchestral',
 'V1-4 V5-7 C8-10 I V11-12 B13-14 F8-10', 'Ein beschwipster Lo-Fi-Song auf einen Trinkabend zu dritt: Dichter, Mond und Schatten.',
 'Ein Krug Wein unter Blumen und niemand zum Mittrinken. Also lädt er den Mond ein, und mit dem Schatten sind sie drei. Nächstes Treffen: am Wolkenfluss.', 'Lo-Fi-Hip-Hop mit Guzheng und Rhodes.', {'ohne': 'I', **UE}),
('Chinese New Year', 'Eunice Tietjens', '„Profiles from China“, Chicago 1917', '13118:855', 11, 'f', 'Electropop',
 'quirky electropop, 124 BPM, bouncy synth bass, erhu riff, toy percussion, firecracker snaps, cheeky playful female vocal, festive and witty', 'metal, sad, country, ambient',
 'V1-3 C4-6 I V1-3 F4-6', 'Ein schelmischer Electropop-Song auf einen bestochenen Küchengott.',
 'Frau Sung verbrennt den alten Küchengott, damit er im Himmel Bericht erstattet, und schmiert ihm vorher Zucker um den Mund. Der neue kostete zehn Kupfermünzen.', 'Verspielter Electropop mit Erhu und Knallfröschen.', {'verbinde': [2, 2, 3, 3, 5]}),
('Baugmaree', 'Toru Dutt', '„Ancient Ballads and Legends of Hindustan“, London 1885', '23245:3664', 14, 'f', 'Trip-Hop',
 'lush trip hop, 84 BPM, sitar loop, slow breakbeat, deep bass, string pads, sensual airy female vocal, tropical garden in moonlight', 'metal, punk, country, happy pop',
 'V1-4 V5-8 C9-14 I V1-4 F9-14', 'Ein üppiger Trip-Hop-Song auf den Garten einer jungen Dichterin.',
 'Tamarinden, Mangos, Palmen und das Rot der Seemul-Blüten wie ein Trompetenstoß. Am schönsten aber ist der Mond hinter dem Bambus, der den Lotus versilbert.', 'Trip-Hop mit Sitar-Loop und Streicherflächen.'),
('Traveller, Must You Go?', 'Rabindranath Tagore', '„The Gardener“ (Nr. 63), London 1913', '6686:1560', 23, 'f', 'Indie-Soul',
 'tender indie soul, 70 BPM, harmonium drone, soft electric piano, brushed drums, sarangi, warm pleading female vocal, balcony lamps at midnight', 'metal, EDM, country, punk',
 'C1-5 V6-10 C1-5 I V11-14 B15-17 F1-5', 'Ein bittender Soul-Song auf einen Gast, der mitten in der Nacht aufbricht.',
 'Die Lampen brennen, das Pferd steht gesattelt. Niemand hat ihn gefesselt, nur mit Liedern und Blicken haben sie ihn gehalten. Was ruft ihn hinaus ins Dunkel?', 'Indie-Soul mit Harmonium und Sarangi.', {'verbinde': [3, 14, 14, 15, 16, 17]}),
('Nights on the Indian Ocean', 'Cale Young Rice', '„Sea Poems“, New York 1921', '31877:1278', 24, 'm', 'Downtempo',
 'balearic downtempo, 92 BPM, rolling soft beat, shimmering guitar, warm pads, ocean waves, santoor sparkle, dreamy male vocal, night on deck', 'metal, punk, country, brass',
 'C1-4 V5-8 V9-12 V13-16 C1-4 I B17-20 V21-24 F1-4', 'Ein träumender Downtempo-Song auf Schiffsnächte unter dem Monsunmond.',
 'Lange Nächte aus Mond, Schaum und Weite: Venus sinkt der Sonne nach, Sirius kreist, und das Land am Ende löst alles auf wie einen Traum.', 'Balearic Downtempo mit Santur und Meeresrauschen.'),
('A Song of Grief', 'Pan Chieh-yü', FF, '48222:5294', 10, 'f', 'Dream-Pop',
 'chinese dream pop ballad, 72 BPM, pipa and guzheng, reverbed electric guitar, sub bass, slow drums, fragile intimate female vocal, autumn chill', 'metal, rap, country, happy',
 'V1-2 V3-6 P7-8 C9-10 I V1-4 P7-8 F9-10', 'Ein zerbrechlicher Dream-Pop-Song auf einen Fächer, den keiner mehr braucht.',
 'Weiß wie Schnee, rund wie der Mond, im Ärmel des Herrn getragen. Doch der Herbst kommt, und der Fächer liegt in der Schachtel, wie die Favoritin selbst.', 'Dream-Pop mit Pipa, Guzheng und viel Hall.', UE),
('The Poet', 'Yone Noguchi', '„The New Poetry: An Anthology“, New York 1920', '65807:10377', 15, 'm', 'Ambient-Pop',
 'cinematic ambient pop, 80 BPM, shakuhachi, koto, slow building taiko, glowing synth pads, reverent male vocal, light rising out of darkness', 'country, punk, rap, funk',
 'V1-4 V5-8 C9-12 I B13-15 F9-12', 'Ein leuchtender Ambient-Pop-Song auf einen, der aus der Tiefe kommt.',
 'Aus dem Dunkel tritt eine funkelnde Gestalt, die Augen zeigen den Weg zu den Sternen. Unter ihrem Blick steht man vom Staub auf und geht dem Wald entgegen.', 'Ambient-Pop mit Shakuhachi, Koto und Taiko.'),
('The Painter on Silk', 'Amy Lowell', '„Men, Women and Ghosts“, New York 1916', '841:4649', 25, 'f', 'Art-Pop',
 'minimal art pop, 88 BPM, repeating piano figure, soft clicks, string quartet, distant military drums growing louder, calm clear female vocal, restrained and tragic', 'metal, country, reggae, EDM drops',
 'V1-4 V5-8 C9-14 V15-18 I B19-25 F9-14', 'Ein stiller Art-Pop-Song auf einen Maler, der im Krieg nur Rosen sieht.',
 'Hört er Trommeln und Hörner, denkt er an rote, gelbe und weiße Rosen. Als die Eroberer kommen, liegt er im Sterben und möchte die Rosen klingen lassen.', 'Art-Pop mit Klavierfigur, Streichquartett und fernen Trommeln.'),
('’Tis My Twentieth Year', 'Manmohan Ghose', '„Primavera: Poems, by Four Authors“, Oxford 1890', '19170:388', 16, 'm', 'Indie-Rock',
 'soaring indie rock, 138 BPM, chiming guitars, driving drums, big anthemic chorus, urgent yearning young male vocal, leaving home by the sea', 'jazz, country, reggae, ambient',
 'V1-4 V5-8 C9-12 I B13-16 F9-12', 'Ein drängender Indie-Rock-Song auf das Fernweh mit zwanzig.',
 'Mit zwanzig liegt die Welt da wie ein Ozean, Ruhm und Liebe winken. Doch der Dichter ahnt, was der Junge am Strand nicht weiß: Vielleicht gibt es keine Heimkehr.', 'Indie-Rock mit läutenden Gitarren und großem Refrain.', {'ohne': r'\*.*'}),
('The Voices of the Wandering Wind', 'Edwin Arnold', '„The Light of Asia“ (Buch 3), London 1879', '8920:1075', 32, 'f', 'Raga-Rock',
 'psychedelic raga rock, 100 BPM, droning sitar and tanpura, swirling organ, tabla with rock drums, ghostly female choir and lead female vocal, windswept mystic trance', 'country, rap, pop, punk',
 'C1-4 V5-8 V9-12 C1-4 I V13-16 V17-20 B21-24 V29-32 F25-28', 'Ein mystischer Raga-Rock-Song auf den Wind, der Prinz Siddhartha weckt.',
 'Der Wind streicht über ein Saiteninstrument, und der junge Buddha hört Geister singen: Alles Leben ist ein Seufzer im Sturm. Steh auf, die Welt wartet.', 'Raga-Rock mit Sitar, Orgel und Geisterchor.'),
('The Coming of the Tide of Night', 'Dhan Gopal Mukerji', '„Sandhya: Songs of Twilight“, San Francisco 1917', '22848:1069', 12, 'm', 'Post-Rock',
 'post rock, 76 BPM, delayed guitars, slow crescendo, esraj, deep drums, whispered then rising male vocal, dusk turning into a sea of stars', 'country, rap, happy pop, brass',
 'V1-4 V5-8 C9-12 I V1-4 F9-12', 'Ein anschwellender Post-Rock-Song auf die Flut der Nacht.',
 'Blasses Zwielicht, dunkle Melodien, dann kommt das schwarze Meer. Sternenseefahrer loten es aus und suchen die Spur des Unendlichen.', 'Post-Rock mit Esraj und langem Crescendo.'),
]
run(13, ALBUM, TEXT, L, __file__)
