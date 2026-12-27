"""English Poems bluejokes - Album 1: baut Liedtexte aus den Gutenberg-Dateien und schreibt lieder.json und beschreibungen.md.
Aufruf: python3 -I lieder.py <Ordner mit den Gutenberg-Textdateien NUMMER.txt>
Aufbau (bau): Zahlen von-bis = Verse des Gedichts (ab 1), R = Refrain; alles Gesungene stammt aus dem Gedicht.
"""
import json, re, sys, pathlib
Q = pathlib.Path(sys.argv[1]); HIER = pathlib.Path(__file__).resolve().parent
ALBUM = 'English Poems bluejokes – Album 1: Lost Neon – Forgotten Poems, Modern Sounds'
ALBUMTEXT = ('Fünfzehn wenig bekannte englischsprachige Gedichte des späten 19. und frühen 20. Jahrhunderts in modernen Stilen von den 1950ern bis heute: '
 'von Disco, Ska, Punk und Surf über Trip-Hop, Drum and Bass und Gothic Metal bis zu Afrobeats, Hyperpop und Lo-Fi. '
 'Die Stimmen kommen aus London, Dublin, New York, Louisville, Hyderabad, Jamaika und dem Land der Mohawk. '
 'Jedes Lied macht eine Stelle des Gedichts zum Refrain; der Wortlaut ist unverändert.\n\n'
 'Alle Texte sind gemeinfrei: Die Verfasser sind seit mehr als 70 Jahren tot (§ 64 UrhG), alle Gedichte erschienen vor 1931 (auch in den USA frei). '
 'Wortlaut geprüft bei Projekt Gutenberg. Musik neu mit Suno erzeugt, keine bestehende Vertonung verwendet.')
# nr, titel, autor, geb, gest, w/m, erschienen in, Gutenberg-Nr, Beginn-Muster, Verszahl, vocal, stilname, style, negative, bau, refrainhinweis, satz, dichter, gedicht, musik
L = []
def lied(**k): L.append(k)
lied(titel='On Broadway', autor='Claude McKay', geb=1890, gest=1948, werk='„Harlem Shadows“, New York, Harcourt, Brace and Company 1922', pg=64989, start='About me young and careless feet', n=16,
 g='female', stil='Disco (1970er)', style='1970s disco, 118 BPM, four-on-the-floor drums, octave bass line, lush string section, funky wah guitar, bright brass, soulful female lead vocal, female backing choir, glittering but lonely, minor key',
 neg='rap, metal, country, ballad, spoken word', bau=[('Verse 1','1-6'),('Chorus','7-8 7-8'),('Verse 2','9-14'),('Chorus','15-16 7-8'),('Final Chorus','7-8 15-16')],
 ref='die Schlusszeilen „Oh wonderful is Broadway—only / My heart, my heart is lonely“',
 satz='Ein glitzernder Disco-Song auf die Einsamkeit mitten im Lichtermeer des Broadway.',
 vita='Claude McKay (1890–1948) wurde auf Jamaika geboren und ging 1912 in die USA. Mit „Harlem Shadows“ wurde er zu einer der ersten großen Stimmen der Harlem Renaissance. Später schrieb er Romane, darunter „Home to Harlem“ (1928).',
 ged='Zwei Strophen zu je acht Versen: Leuchtreklamen, Kutschen, Theater, Cabarets, eine fröhliche Menge. Beide Strophen enden mit demselben Umschlag: Alles strahlt, „only my heart, my heart is lonely“.',
 mus='Disco mit Viervierteltakt, Streichern und Soulstimme. Der Stil passt, weil auch Disco die Einsamkeit auf der Tanzfläche unter Glanz versteckt; das Gedicht bringt seinen Kehrvers schon mit.')
lied(titel="Madam Life's a Piece in Bloom", autor='William Ernest Henley', geb=1849, gest=1903, werk='„Poems“ (Abteilung „Echoes“), London, David Nutt, Ausgabe 1907', pg=1568, start='MADAM Life’s a piece in bloom', n=16,
 g='male', stil='Electro-Swing (2000er)', style='electro swing, 124 BPM, vintage big band brass samples, clarinet, upright bass, swung house beat, vinyl crackle, sly charismatic male vocal, gang backing vocals, darkly humorous, noir cabaret',
 neg='metal, ballad, country, trap', bau=[('Chorus','1-4'),('Verse 1','5-8'),('Verse 2','9-12'),('Chorus','1-4'),('Verse 3','13-16'),('Final Chorus','1-4 3-4')],
 ref='die erste Strophe',
 satz='Ein frecher Electro-Swing auf das Leben als verführerische Dame und den Tod als Schläger im Treppenhaus.',
 vita='William Ernest Henley (1849–1903) aus Gloucester war Dichter, Kritiker und Herausgeber. Durch eine Knochentuberkulose verlor er früh ein Bein; sein Freund Robert Louis Stevenson nahm ihn zum Vorbild für den Piraten Long John Silver. Berühmt ist nur sein Gedicht „Invictus“.',
 ged='Vier knappe Strophen wie eine Gaunergeschichte: Man amüsiert sich mit Madam Life, doch ihr Kumpan, der Tod, wartet auf der Treppe und kassiert. Am Ende geht sie leise zur Tür.',
 mus='Bläser-Samples, Klarinette und Swing-Beat. Die Halbwelt des Gedichts und sein tänzelnder Rhythmus passen zu verruchter Varieté-Musik mit modernem Beat.')
lied(titel='Ballade of an Omnibus', autor='Amy Levy', geb=1861, gest=1889, werk='„A London Plane-Tree, and Other Verse“, London, T. Fisher Unwin 1889', pg=56974, start='Some men to carriages aspire;', n=28, w=1,
 g='female', stil='Ska / Two-Tone (um 1980)', style='two-tone ska revival, 150 BPM, offbeat guitar upstrokes, walking bass, organ bubble, punchy horn section, cheeky British female vocal, gang vocals in chorus, cheerful, danceable',
 neg='metal, ballad, trap, autotune', bau=[('Verse 1','1-4'),('Chorus','5-8'),('Verse 2','9-16'),('Verse 3','17-24'),('Chorus','5-8'),('Outro','25-28 28')],
 ref='„I envy not the rich and great … An omnibus suffices me“ aus der ersten Strophe',
 satz='Ein gut gelaunter Ska auf das Glück, oben auf dem Londoner Pferdebus zu sitzen statt in der Kutsche der Reichen.',
 vita='Amy Levy (1861–1889) aus London war die erste jüdische Studentin am Newnham College in Cambridge. Sie schrieb Gedichte, Essays und Romane wie „Reuben Sachs“. Sie starb mit nur 27 Jahren; „A London Plane-Tree“ war ihr letzter Gedichtband.',
 ged='Eine Ballade nach altem französischem Muster: drei Strophen zu acht Versen und ein Geleit, alle mit demselben Schlussvers „An omnibus suffices me“. Eine Frau fährt allein durch die Großstadt und genießt das Schauspiel der Straßen.',
 mus='Offbeat-Gitarren, Orgel und Bläser. Ska ist britische Stadtmusik mit Witz und Klassenbewusstsein, genau wie dieses Gedicht.')
lied(titel='The Absinthe Drinker', autor='Arthur Symons', geb=1865, gest=1945, werk='„Silhouettes“, 2. Auflage, London, Leonard Smithers 1896', pg=29531, start='GENTLY I wave the visible world away.', n=14,
 g='female', stil='Dream-Pop / Shoegaze (um 1990)', style='dream pop, shoegaze, 84 BPM, washed-out reverb guitars, slow hazy drums, deep warm bass, shimmering synth pads, breathy ethereal female vocal, weightless, half asleep',
 neg='rap, country, brass, metal screams, bright EDM', bau=[('Verse 1','1-4'),('Verse 2','5-8'),('Chorus','9-10 9-10'),('Verse 3','11-14'),('Final Chorus','9-10 13-14')],
 ref='„The world is very fair. The hours are all / Linked in a dance of mere forgetfulness“',
 satz='Ein schwebender Dream-Pop-Song auf den Rausch, in dem die Welt fern und unwirklich wird.',
 vita='Arthur Symons (1865–1945), in Wales geboren, war ein führender Kopf der englischen Décadence. Sein Buch „The Symbolist Movement in Literature“ (1899) machte die französischen Symbolisten in England bekannt und prägte Yeats und T. S. Eliot.',
 ged='Ein Sonett: Die Stimme klingt fremd, der Tag wird zum Traum, die Stunden tanzen, der Sand der Zeit rinnt unbemerkt. Es beschreibt den Reiz des Vergessens und zugleich, wie das Ich sich dabei verliert.',
 mus='Verhallte Gitarren und eine gehauchte Stimme. Das Verschwimmen von Klang und Stimme im Shoegaze entspricht dem Verschwimmen der Wahrnehmung im Gedicht.')
lied(titel='Palanquin Bearers', autor='Sarojini Naidu', geb=1879, gest=1949, werk='„The Golden Threshold“, London, William Heinemann 1905', pg=680, start='Lightly, O lightly we bear her along,', n=12, w=1,
 g='female', stil='Indische Folktronica (2000er)', style='Indian folktronica, 100 BPM, 6/8 swaying groove, tabla, bansuri flute, sitar plucks, soft electronic beats, warm sub bass, airy synth pads, graceful female lead vocal, call and response choir, joyful procession',
 neg='metal, rap, country, distorted guitar', bau=[('Verse 1','1-4'),('Chorus','5-6'),('Verse 2','7-10'),('Chorus','11-12 5-6'),('Bridge','1-2 7-8'),('Final Chorus','5-6 11-12')],
 ref='„Gaily, O gaily we glide and we sing, / We bear her along like a pearl on a string“',
 satz='Ein wiegender Folktronica-Song auf eine Braut, die in einer Sänfte wie eine Perle an der Schnur getragen wird.',
 vita='Sarojini Naidu (1879–1949) aus Hyderabad, die „Nachtigall Indiens“, studierte in London und Cambridge. Sie kämpfte an der Seite Gandhis für die Unabhängigkeit und wurde 1947 als erste Frau Gouverneurin einer indischen Provinz.',
 ged='Das Lied der Sänftenträger. Der Daktylus ahmt ihren federnden Schritt nach; jede Strophe häuft Vergleiche: Blume, Vogel, Stern, Träne einer Braut.',
 mus='Tabla, Bansuri und Sitar über sanfter Elektronik im wiegenden 6/8-Takt. Das Gedicht ist selbst schon ein Arbeits- und Prozessionslied mit Kehrvers, dieser Takt ist sein Versmaß.')
lied(titel='Rain Music', autor='Joseph Seamon Cotter Jr.', geb=1895, gest=1919, werk='„The Book of American Negro Poetry“, hrsg. von James Weldon Johnson, New York, Harcourt, Brace and Company 1922', pg=11986, start='On the dusty earth-drum', n=16,
 g='male', stil='Afrobeats (2010er)', style='afrobeats, 104 BPM, log drum, shakers, talking drum, congas, mellow electric guitar licks, warm bass, smooth male vocal, layered harmonies, call and response, uplifting, rain-soaked summer groove',
 neg='metal, country, ballad, heavy distortion', bau=[('Verse 1','1-4'),('Chorus','5-8'),('Verse 2','9-12'),('Chorus','5-8'),('Bridge','1-4'),('Verse 3','13-16'),('Final Chorus','5-8 15-16')],
 ref='die zweite Strophe „Slender, silvery drumsticks“',
 satz='Ein federnder Afrobeats-Song auf den Regen, der mit silbernen Stöcken die Erde trommelt.',
 vita='Joseph Seamon Cotter Jr. (1895–1919) aus Louisville, Kentucky, war Sohn eines Dichters und arbeitete als Journalist. Seinen Band „The Band of Gideon“ (1918) schrieb er großenteils auf dem Krankenbett. Er starb mit 23 Jahren.',
 ged='Vier kurze Strophen: Die Erde ist eine alte Trommel, die Tropfen sind Trommelstöcke, und Gott ist der große Musiker, der neues Leben hervorruft.',
 mus='Trommeln, Shaker und warme Gitarren. Das ganze Gedicht handelt vom Trommeln, deshalb trägt hier die Perkussion das Lied.')
lied(titel="A Rover's Song", autor='Bliss Carman und Richard Hovey', geb=1861, gest=1929, werk='„Songs from Vagabondia“, Boston, Copeland and Day 1894', pg=18238, start='Snowdrift of the mountains,', nach="A ROVER'S SONG.", n=16,
 daten='Bliss Carman (1861–1929) und Richard Hovey (1864–1900)', rechte='Beide Autoren seit über 70 Jahren verstorben (gest. 1929 und 1900)', kopf='Die Dichter',
 g='male', stil='Surf-Rock (1960er)', style='1960s surf rock, 160 BPM, spring reverb twang guitar, tremolo picking, driving tom drums, combo organ, energetic male vocal, stacked beach harmonies, bright and restless',
 neg='rap, trap, synth pads, metal, slow ballad', bau=[('Verse 1','1-4'),('Chorus','5-8'),('Verse 2','9-12'),('Chorus','5-8'),('Guitar Solo',''),('Verse 3','13-16'),('Final Chorus','5-8 5-8')],
 ref='die zweite Strophe „Snowdrift of the mountains, / Spindrift of the sea … There be no such gypsies / Over earth as we“',
 satz='Ein treibender Surf-Rock-Song auf zwei Freunde, die zwischen Schnee und Gischt durch die Welt ziehen.',
 vita='Der Kanadier Bliss Carman (1861–1929) aus Fredericton und der Amerikaner Richard Hovey (1864–1900) veröffentlichten gemeinsam die „Vagabondia“-Bände, die Freundschaft, Wandern und freies Leben feiern. Wer welches Gedicht schrieb, sagt das Buch nicht.',
 ged='Vier kurze Strophen, alle beginnen mit „Snowdrift of the mountains, / Spindrift of the sea“. Die Schätze der Welt werden geteilt; am Ende dürfen die anderen ihre Königreiche behalten, dem Sänger genügt Joscelyn.',
 mus='Hallende Gitarren und treibende Trommeln. Gischt, Freiheit und Aufbruch sind auch die Welt des Surf-Rock, und der Kehrvers steht schon im Gedicht.')
lied(titel='The Eagle and the Mole', autor='Elinor Wylie', geb=1885, gest=1928, werk='„Nets to Catch the Wind“, New York, Harcourt, Brace and Company 1921', pg=6682, start='Avoid the reeking herd,', n=24, w=1,
 g='female', stil='Punkrock (Ende der 1970er)', style='late 1970s punk rock, 172 BPM, buzzsaw power chords, fast eighth-note bass, raw drums, snarling defiant female vocal, shouted gang chorus, garage production, short and furious',
 neg='synth pads, ballad, jazz, autotune, strings', bau=[('Verse 1','5-8'),('Chorus','1-4'),('Verse 2','9-12'),('Verse 3','13-16'),('Chorus','1-4'),('Bridge','17-20'),('Verse 4','21-24'),('Final Chorus','1-4 1-4')],
 ref='die erste Strophe „Avoid the reeking herd“',
 satz='Ein wütender Punksong auf die Kunst, der Herde aus dem Weg zu gehen: oben wie der Adler oder tief unten wie der Maulwurf.',
 vita='Elinor Wylie (1885–1928) aus New Jersey löste sich mehrfach aus dem Leben, das die Gesellschaft für sie vorsah, und wurde deshalb offen geschnitten. „Nets to Catch the Wind“ machte sie in den 1920er Jahren bekannt; sie schrieb auch vier Romane.',
 ged='Sechs strenge kurze Strophen als Ratschlag: Meide die Herde und ihren Hass. Kannst du nicht fliegen wie der Adler, dann grabe dich ein wie der Maulwurf, zu Wurzeln, Quellen und Knochen. Die erste Strophe wird hier zum Refrain und folgt erst auf die zweite.',
 mus='Schnelle Powerchords und Chorrufe. Die Absage an die Masse ist Punk in Reinform, und die dreihebigen Verse lassen sich wie Parolen rufen.')
lied(titel='Overheard on a Saltmarsh', autor='Harold Monro', geb=1879, gest=1932, werk='Anthologie „The Year’s at the Spring“, London 1920', pg=51488, start='Nymph, nymph, what are your beads?', n=0,
 g=None, stil='Hyperpop-Duett (2020er)', style='hyperpop, 150 BPM, glitchy bubblegum synths, distorted 808 bass, sparkling arpeggios, playful duet, growling mischievous male goblin voice and crystal clear cool female nymph voice, chopped vocals, whimsical dark fairytale',
 neg='acoustic, country, jazz, slow ballad', bau='SALTMARSH',
 ref='„They are better than stars or water …“',
 satz='Ein verspieltes Hyperpop-Duett auf einen Kobold, der die grünen Glasperlen einer Nymphe haben will und immer nur „No“ hört.',
 vita='Harold Monro (1879–1932), in Brüssel als Sohn schottischer Eltern geboren, gründete 1913 in London den „Poetry Bookshop“. Er verlegte und förderte viele Dichter seiner Zeit, sein eigenes Werk geriet darüber in den Hintergrund.',
 ged='Ein belauschtes Gespräch im Salzsumpf, fast ohne Erzähler: Der Kobold bettelt, droht mit Geheul und schwärmt; die Nymphe hat die Perlen selbst vom Mond gestohlen und gibt sie nicht her.',
 mus='Glitzernde Synthies, übersteuerter Bass und zwei Stimmen. Das Künstliche und Überdrehte des Hyperpop passt zu grünem Glas, Mondlicht und Koboldgier; das knappe „No“ wird zum Hook.')
lied(titel='Rapunzel', autor='Adelaide Crapsey', geb=1878, gest=1914, werk='„Verse“, Rochester 1915, hier nach der Ausgabe New York, Alfred A. Knopf 1926', pg=63010, start='All day, all day I brush', n=12, w=1,
 g='female', stil='Trip-Hop (1990er)', style='1990s trip-hop, 80 BPM, slow brushing rhythm loop, dusty breakbeat, deep upright bass, tremolo guitar, eerie strings, smoky restrained female vocal, uneasy, cinematic, dark fairytale',
 neg='happy, EDM, country, metal, bright pop', bau=[('Verse 1','1-4'),('Verse 2','5-8'),('Chorus','3-4 3-4'),('Instrumental Break',''),('Verse 1','1-4'),('Verse 3','9-12'),('Final Chorus','3-4 11-12')],
 ref='„All day I wait and wait. … / Ah, who is there?“',
 satz='Ein dunkler Trip-Hop-Song auf Rapunzel, die in ihrem Turm wartet und nicht weiß, wer heraufkommt.',
 vita='Adelaide Crapsey (1878–1914), geboren in Brooklyn, wuchs in Rochester auf und lehrte am College. Sie erfand das amerikanische Cinquain, eine Strophe aus fünf Versen. Ihr Band „Verse“ erschien erst nach ihrem frühen Tod.',
 ged='Zwölf Verse aus Rapunzels Mund: Sie bürstet, wartet, hört Rufe und lässt das Haar hinab. Jede Strophe endet mit derselben bangen Frage „Ah, who is there?“; zuletzt fürchtet sie die Hexe.',
 mus='Ein schleppender Beat, der an Bürstenstriche erinnert, dazu tiefer Bass und unruhige Streicher. Die kreisende Musik passt zum Warten im Turm, die Spannung bleibt ungelöst wie im Gedicht.')
lied(titel='Haunted', autor='Don Marquis', geb=1878, gest=1937, werk='„Dreams and Dust“, New York, Harper & Brothers 1915', pg=458, start="A GHOST is the freak of a sick man's brain\\?", n=32,
 g='male', stil='Gothic Metal (1990er/2000er)', style='gothic metal, 140 BPM, heavy down-tuned riffs, double bass drums, pipe organ, haunting choir, deep theatrical male vocal, ghostly female backing vocal, horror atmosphere, big melodic chorus',
 neg='reggae, disco, happy, rap, acoustic folk', bau='HAUNTED',
 ref='„And here in the shadows I wait, I wait!“',
 satz='Ein düsterer Gothic-Metal-Song auf das Gespenst eines Ermordeten, das auf seinen Mörder wartet.',
 vita='Don Marquis (1878–1937) aus Walnut, Illinois, war einer der beliebtesten Zeitungskolumnisten New Yorks. Bekannt blieb er durch „archy and mehitabel“, die Gedichte einer Kakerlake auf der Schreibmaschine. Seine ernste Lyrik ist fast vergessen.',
 ged='Der Geist spricht selbst. In vier Strophen verhöhnt er die Ausreden seines Mörders: Der Tropfen sei nur ein Rohr, die Stimme nur der Wind. Jede Strophe endet mit demselben Warten im Schatten.',
 mus='Schwere Riffs, Kirchenorgel und Chor. Schauergeschichte, Drohung und Kehrvers sind wie für Gothic Metal geschrieben.')
lied(titel='The Train Dogs', autor='E. Pauline Johnson (Tekahionwake)', geb=1861, gest=1913, werk='„Flint and Feather“, Toronto, Ausgabe 1917', pg=5625, start='Out of the night and the north;', n=20, w=1,
 g='female', stil='Drum and Bass (1990er bis heute)', style='atmospheric drum and bass, 174 BPM, fast rolling breakbeats, deep reese bass, icy synth pads, arctic wind textures, frame drum, powerful clear female vocal, urgent, wide open northern landscape',
 neg='country, jazz, disco, slow ballad', bau=[('Intro',''),('Verse 1','1-5'),('Verse 2','6-10'),('Chorus','11-15'),('Drop',''),('Verse 3','16-20'),('Chorus','11-15'),('Outro','1-2')],
 ref='die dritte Strophe „Out of the night and the north, / Sinewy, fearless and fleet“',
 satz='Ein rasender Drum-and-Bass-Song auf die Schlittenhunde, die Pelze aus der Arktis nach Süden ziehen.',
 vita='E. Pauline Johnson (1861–1913), Tochter eines Mohawk-Häuptlings und einer Engländerin, wuchs in der Six Nations Reserve in Ontario auf. Unter dem Namen Tekahionwake trug sie ihre Gedichte in ganz Kanada und in London auf der Bühne vor.',
 ged='Vier Strophen im Galopp: Felle von Biber, Marder und Hermelin, wegloser Schnee, der leise Ruf des Treibers und das Wolfsblut der Hunde, der „Schiffe der Nacht und des Nordens“.',
 mus='Schnelle Breakbeats und eisige Flächen. Der Beat läuft wie das Hundegespann: hohes Tempo unten, weite stille Landschaft darüber.')
lied(titel='You Will Not Come Again', autor='Dora Sigerson Shorter', geb=1866, gest=1918, werk='„The Fairy Changeling and Other Poems“, London, John Lane 1898', pg=30184, start='The green has come to the leafless tree,', n=12, w=1,
 g='male', stil='Americana / Country-Ballade (2000er)', style='modern americana country ballad, 76 BPM, fingerpicked acoustic guitar, pedal steel, brushed drums, soft fiddle, weathered tender male vocal, close female harmony in chorus, bare and heartbroken',
 neg='EDM, rap, metal, autotune, bright pop', bau=[('Verse 1','1-4'),('Verse 2','5-8'),('Chorus','4 9-10 4'),('Verse 3','9-12'),('Final Chorus','8 9-10 12')],
 ref='der Kehrvers „You will not come again“, erweitert um „Love will come for the weak lambs’ cry; / Alas for my heart’s dull pain!“',
 satz='Eine schlichte Country-Ballade auf den Frühling, der alles zurückbringt, nur nicht den geliebten Menschen.',
 vita='Dora Sigerson Shorter (1866–1918) aus Dublin war Dichterin und Bildhauerin und gehörte zur irischen Literaturbewegung um Katharine Tynan. Nach ihrer Heirat mit dem Journalisten Clement Shorter lebte sie in England; in ihren Balladen blieb Irland ihr Thema.',
 ged='Drei Strophen mit Kehrvers: Grün, Blüten, Vögel und Lämmer kehren wieder. „In the cycle of change I alone am lone“ – nur das Ich bleibt zurück.',
 mus='Akustikgitarre, Pedal Steel und eine müde Stimme. Balladenton, Naturbilder und Kehrvers verbinden irisches Volkslied und Country seit jeher.')
lied(titel='Submerged', autor='Lola Ridge', geb=1873, gest=1941, werk='„The Ghetto and Other Poems“, New York, B. W. Huebsch 1918', pg=4332, start='I have known only my own shallows', n=13, w=1,
 g='female', stil='Lo-Fi / Bedroom-Pop (2010er)', style='lo-fi bedroom pop, 78 BPM, warm tape hiss, soft electric piano, muted nylon guitar, dusty mellow drum loop, underwater reverb, intimate whispered female vocal, double-tracked harmonies, bittersweet, close and quiet',
 neg='metal, EDM, big drums, brass, belting', bau=[('Verse 1','1-6'),('Chorus','9-10 9-10'),('Verse 2','7-8'),('Chorus','9-13'),('Verse 1','1-6'),('Final Chorus','9-13')],
 ref='„Oh, could I now dive / Into the unexplored deeps of me“',
 satz='Ein leiser Lo-Fi-Song auf den Wunsch, endlich in die eigene Tiefe zu tauchen.',
 vita='Lola Ridge (1873–1941), geboren in Dublin, wuchs in Neuseeland und Australien auf und ging 1907 in die USA. In New York schrieb sie über Einwanderer und Arbeiter und gab die Zeitschriften „Others“ und „Broom“ mit heraus.',
 ged='Dreizehn freie Verse: Das Ich kennt nur seine seichten, sicheren Stellen und fürchtet Stille und Abgrund. Dann kippt das Gedicht in den Wunsch, hinabzutauchen und das Beste ans Licht zu holen.',
 mus='Bandrauschen, E-Piano und eine fast geflüsterte Stimme wie unter Wasser. Das Gedicht ist ein Selbstgespräch, so nah und unfertig wie eine Aufnahme aus dem Schlafzimmer.')
lied(titel='Dregs', autor='Ernest Dowson', geb=1867, gest=1900, werk='„Decorations“, London, Leonard Smithers 1899, hier nach „The Poems and Prose of Ernest Dowson“', pg=8497, start='The fire is out, and spent the warmth thereof', n=11,
 g='male', stil='Jazz-Ballade (1950er)', style='1950s smoky jazz ballad, 66 BPM, brushed drums, upright bass, muted trumpet, late-night piano, weary baritone crooner, closing-time bar atmosphere, slow fade, intimate',
 neg='EDM, metal, trap, choir, uptempo', bau=[('Verse 1','1-6'),('Chorus','2 11'),('Muted Trumpet Solo',''),('Verse 2','7-10'),('Final Chorus','11 2 11')],
 ref='„(This is the end of every song man sings!)“ und seine Abwandlung im Schlussvers',
 satz='Eine späte Jazz-Ballade auf den Bodensatz im Glas: das Ende von Liebe, Hoffnung und allen Liedern.',
 vita='Ernest Dowson (1867–1900) war einer der Dichter der englischen Décadence. Seine Wendungen „days of wine and roses“ und „gone with the wind“ kennt fast jeder, ihn selbst kaum jemand. Er starb mit 32 Jahren in Armut.',
 ged='Das Feuer ist aus, der Wein getrunken, der Rest bitter. Geister gehen mit, eine Geliebte, vielleicht ein Freund. Man wartet, dass der Vorhang fällt. Darum steht das Lied am Schluss des Albums.',
 mus='Besen, Kontrabass und gedämpfte Trompete. Letzte Runde, leere Bar: Dafür hat das 20. Jahrhundert die Jazz-Ballade erfunden.')

KURZ = {    # Erscheinungsort und -jahr ohne Verlag, nur fuer die Suno-Caption
 'On Broadway': '„Harlem Shadows“, New York 1922', "Madam Life's a Piece in Bloom": '„Poems“, London, Ausgabe 1907', 'Ballade of an Omnibus': '„A London Plane-Tree“, London 1889',
 'The Absinthe Drinker': '„Silhouettes“, London 1896', 'Palanquin Bearers': '„The Golden Threshold“, London 1905', 'Rain Music': '„The Book of American Negro Poetry“, New York 1922',
 "A Rover's Song": '„Songs from Vagabondia“, Boston 1894', 'The Eagle and the Mole': '„Nets to Catch the Wind“, New York 1921', 'Overheard on a Saltmarsh': '„The Year’s at the Spring“, London 1920',
 'Rapunzel': '„Verse“, Ausgabe New York 1926', 'Haunted': '„Dreams and Dust“, New York 1915', 'The Train Dogs': '„Flint and Feather“, Toronto, Ausgabe 1917',
 'You Will Not Come Again': '„The Fairy Changeling“, London 1898', 'Submerged': '„The Ghetto and Other Poems“, New York 1918', 'Dregs': '„Decorations“, London 1899'}
def quelle(l):
    t = (Q/f"{l['pg']}.txt").read_text(encoding='utf-8-sig').replace('\r', '')
    z = t.split('\n'); treffer = [i for i, x in enumerate(z) if re.match(r'\s*'+l['start'], x)]
    ab = max((i for i, x in enumerate(z) if x.strip() == l['nach']), default=0) if l.get('nach') else None
    i = treffer[-1] if ab is None else next(i for i in treffer if i > ab)
    if l['titel'] == 'Overheard on a Saltmarsh':
        v = [x.strip() for x in z[i:i+45]]; v = v[:next(k for k, x in enumerate(v) if x == 'HAROLD MONRO')]
        return [x for x in v if x and not x.startswith('[')]
    v = [x.strip().replace('_', '') for x in z[i:i+80] if x.strip()]
    if 'hate!' in v: k = v.index('hate!'); v[k-1:k+1] = [v[k-1]+' hate!']    # im Druck umbrochener Vers
    return v[:l['n']]
def sing(v):   # nur Satzzeichen und Versalien des Erstdrucks fuer Suno, kein Wort geaendert
    v = re.sub(r'(\s?\.){3,}', '…', v.replace('--', '—')); m = re.match(r'(A )?([A-Z]{2,})\b', v)
    return v.replace(m[2], m[2].capitalize() if not m[1] else m[2].lower(), 1) if m else v
def baue(l, v):
    if l['bau'] == 'SALTMARSH':
        no = [i for i, x in enumerate(v) if x == 'No.']; f = lambda a: v.index(a)
        assert len(v) == 21, (len(v), v)
        ko = v[f('They are better than stars or water,'):f('They are better than stars or water,')+4]
        return [('Verse 1 - Goblin (male)', v[0:1]), ('Nymph (female)', [v[1]+' '+v[2]]), ('Goblin (male)', v[3:4]), ('Nymph (female)', v[4:5]), ('Goblin (male)', v[5:6]), ('Nymph (female)', v[6:7]),
          ('Goblin (male)', v[7:9]), ('Nymph (female)', v[9:10]), ('Chorus - Goblin and Nymph', ko), ('Bridge - Nymph (female)', v[14:15]), ('Goblin (male)', v[15:16]), ('Nymph (female)', v[16:17]),
          ('Verse 2 - Goblin (male)', v[17:20]), ('Nymph (female)', v[20:21]), ('Final Chorus - Goblin and Nymph', ko), ('Outro - Goblin (male)', v[19:20]), ('Nymph (female)', v[20:21])]
    if l['bau'] == 'HAUNTED':
        s = [i for i, x in enumerate(v) if 'here in the shadows I wait' in x]; assert len(s) == 4 and s[3] == 31, s
        r = [0]+[i+1 for i in s]; k = v[s[1]]
        aus = []
        for n in range(4): aus += [(f'Verse {n+1}', v[r[n]:s[n]]), ('Chorus' if n < 3 else 'Final Chorus', [v[s[n]], k if n else v[s[1]]])]
        return aus
    aus = []
    for name, b in l['bau']:
        z = []
        for t in b.split():
            a, _, e = t.partition('-'); z += v[int(a)-1:int(e or a)]
        aus.append((name, z))
    return aus
if __name__ == '__main__':
    md = [f'# {ALBUM}', '', ALBUMTEXT, '']; js = []
    for nr, l in enumerate(L, 1):
        v = quelle(l); teile = baue(l, v); benutzt = {x for _, z in teile for x in z}
        fehlt = [x for x in v if x not in benutzt and l['titel'] != 'Overheard on a Saltmarsh']
        assert not fehlt, (l['titel'], fehlt)
        text = '\n\n'.join('\n'.join([f'[{n}]']+[sing(x) for x in z]) for n, z in teile)
        wer = 'Autorin' if l.get('w') else 'Autor'
        cap = (f"Lied: „{l['titel']}“ · Text: „{l['titel']}“, {l.get('daten') or l['autor']+' ('+str(l['geb'])+'–'+str(l['gest'])+')'}, aus {l['werk']} (Projekt Gutenberg Nr. {l['pg']}, Public Domain). "
          f"{l.get('rechte') or wer+' seit über 70 Jahren verstorben (gest. '+str(l['gest'])+')'}, daher gemeinfrei (§ 64 UrhG; Schutz erloschen mit Ablauf {l['gest']+70}; auch in den USA frei, da vor 1931 veröffentlicht). "
          f"Wortlaut unverändert; als Refrain wiederholt: {l['ref']}; kein neues urheberrechtlich relevantes Werk. Musik neu mit Suno erzeugt, keine bestehende Vertonung verwendet.\n\n"
          f"{l['satz']}\n\n{l.get('kopf') or ('Die Dichterin' if l.get('w') else 'Der Dichter')}: {l['vita']}\n\nDas Gedicht: {l['ged']}\n\nMusikstil: {l['mus']}")
        kurz = (f"Lied: „{l['titel']}“ · Text: „{l['titel']}“, {l.get('daten') or l['autor']+' ('+str(l['geb'])+'–'+str(l['gest'])+')'}, aus {KURZ.get(l['titel'], l['werk'])} (Projekt Gutenberg Nr. {l['pg']}, Public Domain). "
          f"{l.get('rechte') or wer+' seit über 70 Jahren verstorben (gest. '+str(l['gest'])+')'}, daher gemeinfrei (§ 64 UrhG). Wortlaut unverändert, ein Abschnitt als Refrain wiederholt; kein neues urheberrechtlich relevantes Werk.\n\n{l['satz']}")
        assert len(kurz) <= 500, (l['titel'], len(kurz))    # Grenze der Suno-Caption
        js.append(dict(caption=kurz, nr=nr, title=f"{l['titel']} – {l['autor']}", stil=l['stil'], style=l['style'], negative_style=l['neg'], vocal_gender=l['g'], lyrics=text, beschreibung=cap, gedicht=v))
        md += ['---', '', f"## {nr} · {l['titel']} – {l['stil']}", '', '**Caption in Suno (höchstens 500 Zeichen):**', '', kurz, '', '**Ausführliche Beschreibung:**', '', cap, '', '<details><summary>Liedtext für Suno</summary>', '', '```', text, '```', '', f"Stil: {l['style']}", '', '</details>', '']
        print(f"{nr:2} {l['titel']:32} {len(v):2} Verse, gesungen {sum(len(z) for _, z in teile):2}, {len(re.sub(r'\[.*?\]', '', text).split()):3} Wörter, Beschreibung {len(cap)} Zeichen | {l['stil']}")
    print('Playlisttext', len(ALBUMTEXT), 'Titel', len(ALBUM))
    (HIER/'lieder.json').write_text(json.dumps(dict(album=ALBUM, albumtext=ALBUMTEXT, lieder=js), ensure_ascii=False, indent=1)+'\n'); (HIER/'beschreibungen.md').write_text('\n'.join(md))
