import json, sys
def a(t): return {"typ":"absatz","text":t}
def akk(titel, bl, **kw): d={"typ":"akkordeon","titel":titel,"bloecke":bl}; d.update(kw); return d
def gs(teil, **kw): d={"typ":"gs","teil":teil}; d.update(kw); return d
def warum(*ps): return akk("Warum das wirkt",[a(p) for p in ps])
def q(t): return {"typ":"quelle","text":t,"url":None}
def doi(d): u="https://doi.org/"+d.replace("(","%28").replace(")","%29"); return f"[https://doi.org/{d}]({u})"

einstieg = {"id":"einstieg","rubrik":"einstieg","header":"medien/bilder/rubrik/einstieg-portal.webp",
 "titel":"Dein Einstieg: Vom Aufspüren zum Umschreiben","bloecke":[
 a("In Kapitel 5 hast du einen Satz von deiner Gästeliste geholt. Vielleicht so etwas wie „Ich bin nicht gut genug“ oder „Ich darf keine Fehler machen“. Jetzt schreibst du ihn um."),
 a("Eine ehrliche Ansage vorweg: Ein Satz, der seit Jahren auf deiner Gästeliste steht, verschwindet nicht an einem Nachmittag. Dein Türsteher hat jahrelang Beweise für ihn gesammelt. Was ihn ins Wanken bringt, ist genau das: neue Beweise. Die sammelst du in diesem Kapitel."),
 {"typ":"callout","art":"tipp","text":"**Du musst den neuen Satz nicht sofort fühlen. Du musst ihm Beweise liefern.**"},
 {"typ":"ueberschrift","text":"Dein Satz"},
 a("Deine gespeicherten Sätze findest du unter „Meine Glaubenssätze“. Noch keinen Satz gefunden? Dann starte mit dem Glaubenssatz-Detektor in Kapitel 5 oder schreib deinen Satz einfach selbst auf."),
 gs("satz"),
 {"typ":"xlink","id":"glaubenssatz-detektor","anker":"sammlung","titel":"Meine Glaubenssätze","text":"Deine gesammelten Sätze ansehen und gewichten"},
 akk("Welchen Satz nehme ich zuerst?",[a("Nimm für den Anfang nicht unbedingt deinen schwersten Satz. Gut geeignet ist ein Satz, der sich mittelstark wahr anfühlt (etwa 4 bis 7 von 10) und dich im Alltag spürbar etwas kostet. Mit ihm lernst du die Schritte, ohne dich gleich zu überfordern. Die großen Sätze kommen danach dran, und dann kennst du den Weg schon.")]),
 akk("Wann solltest du dir Unterstützung holen?",[a("Hängt dein Satz an sehr belastenden Erinnerungen, arbeite nicht allein daran. Sprich mit einem Menschen, dem du vertraust, oder mit einer Fachperson. Hilfe-Adressen findest du in der Einführung."),
   {"typ":"knopf","ziel":"#/einfuehrung/hilfe","label":"Zu den Hilfe-Adressen","icon":"info"}]),
 ],"lese":None}

brainfact = {"id":"brainfact","rubrik":"brainfact","header":"medien/bilder/rubrik/brainfact.webp",
 "titel":"Brain-Fact: Wie ändert sich ein Glaubenssatz?","bloecke":[
 a("Du kannst dir hundertmal sagen, dass du gut genug bist, und es trotzdem nicht glauben. Warum eigentlich? Und was hilft stattdessen?"),
 {"typ":"audio","id":"k06-podcast","titel":"Episode 6","art":"podcast","status":"in-produktion"}],
 "lese":[
 a("Ein Glaubenssatz ändert sich selten, weil dich jemand vom Gegenteil überzeugt. Er ändert sich, wenn du anfängst, Erfahrungen zu machen, die nicht zu ihm passen. Darum hat dein Weg vier Etappen:"),
 {"typ":"liste","geordnet":True,"punkte":[
  "**Wackeln:** Du prüfst den Satz und findest einen neuen, den du dir glauben kannst.",
  "**Testen:** Du probierst im Alltag aus, ob der alte Satz recht hat.",
  "**Sammeln:** Sieben Tage lang gibst du deinem Türsteher einen neuen Suchauftrag.",
  "**Verankern:** Du schaust auf deine Beweise und legst fest, wann der neue Satz zum Einsatz kommt."]},
 a("Programme, die Prüfen und Ausprobieren verbinden, stärkten in Studien das Selbstwertgefühl, am deutlichsten, wenn man über mehrere Wochen dranbleibt (Kolubinski et al., 2018). Und angehende Therapeutinnen und Therapeuten, die beides an sich selbst ausprobierten, fanden das Ausprobieren überzeugender als das reine Nachdenken (Bennett-Levy, 2003). Kurz gesagt: Erleben schlägt Grübeln."),
 akk("Warum nicht einfach „Ich bin toll“ vor dem Spiegel sagen?",[a("Weil ein Satz, den du dir nicht glaubst, vermutlich eher zum Streit mit dir selbst wird. In einer bekannten Studie fühlten sich Menschen mit wenig Selbstvertrauen nach dem Wiederholen von „Ich bin liebenswert“ sogar schlechter (Wood et al., 2009). Eine spätere Wiederholung mit zwei Studien fand zwar keinen Schaden, aber auch keinen Nutzen (Flynn & Bordieri, 2020). Deshalb suchst du hier keinen Poster-Spruch, sondern einen Satz, der für dich stimmt.")]),
 a("Und noch etwas: Tief verankerte Sätze lassen sich im Alltag nicht immer leicht erwischen, weil sie sich so selbstverständlich anfühlen. Deshalb findest du am Ende des Kapitels einen Werkzeugkasten mit Übungen, die anders ansetzen, zum Beispiel über innere Bilder. Sie ersetzen die vier Etappen nicht, aber sie können dir einen zweiten Zugang öffnen.")],
 "merkzettel":[{"typ":"liste","geordnet":False,"punkte":[
  "Ein Glaubenssatz ist eine Vermutung über dich, keine Tatsache. Er hält sich, weil dein Türsteher jahrelang Beweise für ihn gesammelt hat.",
  "Er ändert sich selten durch Überreden, eher durch neue Erfahrungen, die nicht zu ihm passen. Kurz: Erleben schlägt Grübeln.",
  "Dein Weg hat vier Etappen: Wackeln (Satz prüfen, neuen finden), Testen (Mini-Experiment im Alltag), Sammeln (7 Abende Gegenbeweise), Verankern (Wenn-dann-Plan: „Wenn [Situation], dann sage ich mir: [neuer Satz].“).",
  "Dein neuer Satz muss stimmen, nicht glänzen: Glaub ihn dir mindestens zu 6 von 10. Spiegel-Sprüche, die du dir nicht glaubst, helfen vermutlich nicht.",
  "Im Werkzeugkasten am Ende findest du Übungen mit einem anderen Zugang, etwa über innere Bilder."]}]}

e1 = akk("Etappe 1 · Wackeln: Der Realitäts-Check · ca. 20–30 Min.",[
 a("**Wofür:** Du bringst deinen alten Satz zum Wackeln und findest einen neuen, den du dir wirklich glauben kannst."),
 a("**Schritt 1: Dein alter Satz.** Schreib ihn wörtlich auf, so wie er in deinem Kopf klingt. Wie wahr fühlt er sich gerade an, von 0 bis 10? Spür kurz nach: Was macht er mit dir, wenn er auftaucht?"),
 gs("e1-alt"),
 a("**Schritt 2: Fünf Fragen.** Nimm dir für jede einen Moment. Spür nach, bevor du schreibst, und beantworte sie ehrlich. Kurze Stichworte reichen."),
 gs("e1-fragen", fragen=[
  {"feld":"dafuer","text":"Was spricht für den Satz? (Du darfst ehrlich sein. Es geht nicht ums Schönreden.)"},
  {"feld":"dagegen","text":"Was spricht dagegen? Auch kleine Dinge zählen."},
  {"feld":"anders","text":"Wann war es schon einmal anders?"},
  {"feld":"freund","text":"Was würdest du deinem besten Freund oder deiner besten Freundin sagen, wenn er oder sie genau das über sich glauben würde? Und was würde dir ein Mensch sagen, der an dich glaubt?"},
  {"feld":"herkunft","text":"Wem gehört dieser Satz eigentlich ursprünglich? Hast du ihn dir selbst ausgesucht, oder hat ihn jemand auf deine Gästeliste geschrieben?"}]),
 a("**Hilfreich:** Sprich dich beim Antworten mit deinem Vornamen an, so wie ein Freund mit dir reden würde. „Lukas, das hast du letztes Mal auch hinbekommen.“ Das schafft Abstand."),
 a("**Schritt 3: Dein neuer Satz.** Formuliere einen Satz, der stimmt und den du dir mindestens zu 6 von 10 glaubst. Ist der Sprung zu groß, nimm einen Zwischenschritt. Formulierungen wie „Ich lerne gerade …“ oder „Ich bin dabei …“ helfen dabei."),
 {"typ":"tabelle","kopf":["Alter Satz","Zu groß","Besser"],"zeilen":[
  ["Ich bin nicht gut genug.","Ich bin großartig.","Ich kann einiges gut, und anderes lerne ich noch."],
  ["Ich darf keine Fehler machen.","Ab jetzt mache ich alles richtig.","Ich darf mich irren. Ein Fehler sagt etwas über eine Entscheidung, nicht über meinen Wert."],
  ["Ich bin kein Prüfungstyp.","Ich rocke jede Prüfung.","Ich lerne gerade, in Prüfungen ruhiger zu bleiben."],
  ["Ich gehöre nicht dazu.","Alle mögen mich.","Es gibt Menschen, bei denen ich willkommen bin."]]},
 gs("e1-neu"),
 a("**Schritt 4: Gegencheck.** Wie wahr fühlt sich dein neuer Satz an, von 0 bis 10? Liegt er unter 6, mach ihn kleiner, bis er passt. Lieber ein ehrlicher kleiner Satz als ein großer, der nicht trägt."),
 gs("e1-check"),
 warum("Die Fragen stammen aus der kognitiven Verhaltenstherapie (Beck). Sie zeigen dir, dass dein Satz eine Vermutung ist und keine Tatsache. Die Freundes-Frage schafft Abstand zu dir selbst. Die Forschung nennt das Selbst-Distanzierung. Schon wer in Stressmomenten mit sich spricht wie mit einer anderen Person, erlebt weniger Anspannung (Kross et al., 2014).",
  "Ehrlich gesagt: Prüfen allein überzeugt vor allem den Kopf. Damit der neue Satz auch im Bauch ankommt, brauchst du Erfahrungen. Dafür sind Etappe 2 und 3 da.")], id="etappe1")

e2 = akk("Etappe 2 · Testen: Dein Mini-Experiment · 5 Min. planen, dann im Alltag",[
 a("**Wofür:** Du prüfst im echten Leben, ob dein alter Satz recht hat. Das ist sehr wahrscheinlich der stärkste Hebel in diesem Kapitel."),
 a("**Schritt 1: Die Vorhersage.** Was würde dein alter Satz sagen, was passiert, wenn du dich anders verhältst als sonst? Schreib es konkret auf. Wie sicher bist du dir, von 0 bis 10?"),
 a("**Schritt 2: Dein Experiment.** Such dir eine kleine Situation in den nächsten Tagen, in der dich der alte Satz sonst ausbremst. Klein und machbar schlägt groß und mutig."),
 {"typ":"tabelle","kopf":["Alter Satz","Mögliches Mini-Experiment"],"zeilen":[
  ["Ich darf keine Fehler machen.","Gib eine Aufgabe ab, die zu 80 Prozent fertig ist, statt sie zum dritten Mal zu überarbeiten. Oder triff eine kleine Entscheidung (Essen, Wochenendplan) innerhalb von zwei Minuten und bleib dabei."],
  ["Wenn ich Nein sage, mögen sie mich nicht mehr.","Sag zu einer kleinen Bitte freundlich Nein."],
  ["Ich bin nicht interessant.","Erzähl in der Gruppe eine Kleinigkeit aus deinem Tag."],
  ["Ich gehöre nicht dazu.","Schlag jemandem aus deinem Umfeld (Arbeit, Uni, Verein, Nachbarschaft) etwas Kleines gemeinsam vor, zum Beispiel einen Kaffee oder einen Spaziergang."]]},
 gs("e2-plan"),
 a("**Schritt 3: Mach es, ohne Hintertür.** Lass die kleinen Absicherungen weg, mit denen du dich sonst schützt. Beim Nein: kein langes Rechtfertigen, keine dreifache Entschuldigung. Bei der 80-Prozent-Aufgabe: kein „Sorry, ist noch nicht gut“ vorweg. In der Gruppe: deine Geschichte nicht vorher kleinreden („Ist eh langweilig, aber …“). Warum? Geht es gut aus, glaubt dein Türsteher sonst, nur die Absicherung hätte dich gerettet, und der alte Satz bleibt unangetastet."),
 a("**Schritt 4: Die Auswertung.** Was ist wirklich passiert? Was davon hatte dein alter Satz vorhergesagt? Was nimmst du mit? Wie wahr fühlt sich der alte Satz jetzt an?"),
 gs("e2-auswertung"),
 a("**Und wenn es schiefgeht?** Dann lernst du trotzdem etwas. Oft war es weniger schlimm als befürchtet, oder du hast gemerkt, dass du es aushältst. Ein Experiment kann nicht scheitern, es liefert immer Daten."),
 a("**Deine Grenze:** Nichts, was dich oder andere gefährdet. Fang klein an."),
 warum("Solche Verhaltensexperimente sind ein fester Baustein der kognitiven Verhaltenstherapie. Angehende Therapeutinnen und Therapeuten, die sie an sich selbst ausprobiert haben, fanden sie überzeugender für die Veränderung von Überzeugungen als das reine Prüfen auf Papier (Bennett-Levy, 2003). Der Grund ist vermutlich einfach: Wenn dein Gehirn etwas anderes erlebt, als es erwartet hat, muss es nachbessern.")], id="etappe2")

e3 = akk("Etappe 3 · Sammeln: 7 Abende, 7 Gegenbeweise · je 1 Min.",[
 a("Das ist deine Mission Alltag, das nächste Unterkapitel. Nach sieben Abenden kommst du hierher zurück zu Etappe 4."),
 {"typ":"knopf","ziel":"#/k/06/mission","label":"Zur Mission Alltag","icon":"right"}], id="etappe3")

e4 = akk("Etappe 4 · Verankern: Dein Satz im Alltag · Tag 7, ca. 10 Min.",[
 a("**Wofür:** Du siehst, was sich bewegt hat, und sorgst dafür, dass der neue Satz im richtigen Moment da ist."),
 a("**Schritt 1: Dein Rückblick.** Bewerte beide Sätze noch einmal von 0 bis 10. Wie wahr fühlt sich der alte Satz heute an? Und der neue? Vergleiche mit Tag 1."),
 gs("e4-rueckblick"),
 a("**Schritt 2: Nachschärfen.** Passt dein neuer Satz noch? Vielleicht darf er jetzt ein Stück größer werden."),
 gs("e4-neu"),
 a("**Schritt 3: Dein Wenn-dann-Plan.** Überleg dir, in welcher Situation der alte Satz am häufigsten anklopft. Dann legst du fest:"),
 a("*„Wenn [Situation], dann sage ich mir: [neuer Satz].“*"),
 a("Zum Beispiel: *„Wenn ich eine Entscheidung vor mir herschiebe, weil sie falsch sein könnte, dann sage ich mir: Ich darf mich irren. Ein Fehler sagt etwas über eine Entscheidung, nicht über meinen Wert.“*"),
 gs("e4-wenndann"),
 a("**Schritt 4 (wenn du magst): Laut sagen.** Steh auf, richte dich auf und sag deinen neuen Satz einmal laut. Probier aus, ob sich das für dich anders anfühlt als nur im Kopf."),
 a("**Umgeschrieben?** Wenn du deinen neuen Satz mindestens zu 6 von 10 glaubst und deine Gegenbeweise gesammelt hast, darfst du ihn als „Umgeschrieben“ markieren. Der alte Satz wird vermutlich trotzdem ab und zu anklopfen. Das ist normal. Dann hast du deine Beweisliste und deinen Wenn-dann-Plan."),
 gs("e4-fertig"),
 warum("Wenn-dann-Pläne gehören zu den am besten belegten Werkzeugen, um Vorsätze im Alltag umzusetzen. In einer Auswertung von 94 Studien erreichten Menschen ihre Ziele damit deutlich häufiger (Gollwitzer & Sheeran, 2006). Der Plan nimmt dir die Entscheidung im entscheidenden Moment ab.")], id="etappe4")

werkzeug = {"id":"werkzeug","rubrik":"werkzeug","header":"medien/bilder/rubrik/mindhack.webp",
 "titel":"Dein Werkzeug: In 4 Etappen zum neuen Satz","bloecke":[
 a("Die vier Etappen bauen aufeinander auf. In dieser Reihenfolge ist die Studienlage am stärksten. So sieht dein Plan aus:"),
 {"typ":"bild","src":"medien/bilder/k06/vier-etappen.webp","alt":"Eine junge Frau im grünen Hoodie geht einen ansteigenden Weg hinauf ins warme Licht. Hinter ihr zerbröckelt ein dunkler Felsbrocken mit glühenden Rissen, am Weg leuchten ein kleiner Glaskolben mit Funken, ein Glas mit leuchtenden Kugeln und oben ein Anker."},
 {"typ":"liste","geordnet":False,"punkte":[
  "**Heute:** Etappe 1 (ca. 20–30 Minuten). Nimm dir Ruhe dafür, es geht ums Nachspüren, nicht ums schnelle Ausfüllen. Danach planst du Etappe 2 (ca. 5 Minuten) und setzt sie in den nächsten Tagen um.",
  "**Die nächsten 7 Abende:** Etappe 3, deine Mission Alltag (je 1 Minute)",
  "**Tag 7:** Etappe 4 (ca. 10 Minuten)"]},
 e1, e2, e3, e4],"lese":None}

mission = {"id":"mission","rubrik":"mission","header":"medien/bilder/rubrik/mission-alltag.webp",
 "titel":"Mission Alltag: 7 Abende, 7 Gegenbeweise","bloecke":[
 a("Das ist Etappe 3 deines Weges. Erinnerst du dich an die Farbensuche aus Kapitel 1? Was du suchst, findest du. Bisher hat dein Türsteher nur nach Beweisen für deinen alten Satz gesucht. Ab heute bekommt er einen neuen Suchauftrag."),
 a("**So geht's:**"),
 {"typ":"liste","geordnet":True,"punkte":[
  "Jeden Abend schreibst du **einen** Gegenbeweis auf. Etwas, das heute nicht zu deinem alten Satz gepasst hat.",
  "Klein zählt. Ein Stichwort reicht.",
  "Hast du einen Abend verpasst? Mach einfach am nächsten weiter.",
  "An Tag 7 gehst du zurück zu Etappe 4 unter „Dein Werkzeug“."]},
 gs("mission"),
 a("**Beispiel für „Ich gehöre nicht dazu“:**"),
 {"typ":"liste","geordnet":False,"punkte":[
  "Tag 1: Lea hat mir im Chat geantwortet.",
  "Tag 2: In der Mittagspause hat mich jemand gefragt, ob ich mitkomme.",
  "Tag 3: Mein Mitbewohner hat mir Kaffee mitgebracht."]},
 a("**Zu zweit geht's leichter:** Such dir einen Menschen, dem du vertraust, und verabrede: „An Tag 7 schicke ich dir meinen besten Gegenbeweis.“"),
 a("**Dein Satz sitzt besonders tief?** Manche Sätze sind so selbstverständlich, dass du sie im Alltag kaum erwischst. Dann nimm dir zusätzlich eine Übung aus dem Werkzeugkasten am Ende des Kapitels. Sie setzen anders an, zum Beispiel über innere Bilder."),
 warum("Dein Gehirn sucht bevorzugt nach Bestätigung für das, was es schon glaubt. Diese Brille kennst du aus den vorherigen Kapiteln. Das Gegenbeweis-Tagebuch dreht den Spieß um. In der Fachliteratur heißt es „positives Datenlogbuch“ (Padesky, 1994). Für sich allein ist es kaum untersucht. Es ist aber ein klassischer Baustein der kognitiven Verhaltenstherapie, wenn es darum geht, tiefe Überzeugungen zu verändern (Padesky, 1994).")],"lese":None}

werkzeugkasten = {"id":"werkzeugkasten","rubrik":"werkzeugkasten","header":"medien/bilder/rubrik/mindhack.webp",
 "titel":"Extra: Dein Werkzeugkasten zur Glaubenssatz-Arbeit","bloecke":[
 a("Es gibt noch weitere Wege, einen Glaubenssatz umzuwandeln. Hier findest du einen, der ganz anders ansetzt als die vier Etappen: über innere Bilder statt über Worte. Er ergänzt deinen Weg, ersetzt ihn aber nicht. Die Studienlage ist hier dünner als bei den vier Etappen."),
 akk("Die 3 Stühle · Audio, ca. 17 Min.",[
  a("**Wofür:** Für dich, wenn du gern mit inneren Bildern arbeitest und deinem neuen Satz ein Gefühl geben willst."),
  {"typ":"liste","geordnet":False,"punkte":["Wenn du den neuen Satz verstehst, aber noch nicht spürst","Als Ergänzung zu Etappe 1, an einem ruhigen Abend"]},
  {"typ":"bild","src":"medien/bilder/k06/drei-stuehle.webp","alt":"Drei Stühle in einem ruhigen, traumartigen Raum: links ein wackeliger, hässlicher Stuhl mit rötlichem Schimmer, in der Mitte ein schlichter Holzstuhl, rechts ein großer, einladender Sessel mit grünem Leuchten. Am Horizont fliegt ein leuchtender Gegenstand auf eine kleine Insel zu."},
  a("**Was passiert?** Du stellst dir drei Stühle vor: einen unbequemen, hässlichen, auf dem dein alter Satz liegt, einen ganz normalen und deinen Lieblingssessel. Dein alter Satz bekommt die Form eines Gegenstands. Er fliegt weit weg hinter den Horizont und landet auf einer kleinen Insel. Dort kümmert sich ein liebevolles Wesen um ihn. Wer oder was das ist, entscheidest du. Verändert kommt er zurück und landet am Ende als neuer Satz auf deinem Sessel."),
  a("**Volle Transparenz:** Das ist keine Hypnose und kein Esoterik-Kram. Es ist geführte Vorstellungskraft, so wie du beim Lesen eines guten Buchs Bilder im Kopf hast. Du hast jederzeit die Kontrolle. Wenn sich etwas unangenehm anfühlt, öffnest du die Augen und steigst aus. Es gibt kein Richtig oder Falsch."),
  a("**Deine Vorbereitung:** Nimm zu Beginn einen Alltagssatz, um die Übung kennenzulernen. Wenn du sie kennst, kannst du dich auch an schwerere Sätze wagen. Merkst du, dass dich etwas stark aufwühlt, mach eine Pause und hol dir Unterstützung. Kopfhörer auf, ruhiger Ort, bequeme Haltung."),
  {"typ":"audio","id":"k06-3-stuehle","titel":"Die 3 Stühle","art":"uebung","status":"fertig"},
  a("**Danach:** Notier dir kurz, wie dein Gegenstand vorher und nachher aussah und welcher Satz auf dem Sessel lag. Vielleicht passt er sogar besser als dein neuer Satz aus Etappe 1."),
  warum("In Laborstudien lösten innere Bilder stärkere Gefühle aus als dieselben Inhalte in Worten (Holmes & Mathews, 2005). Darum kann Bildarbeit dort ansetzen, wo du einen Satz im Kopf schon verstanden hast, er im Bauch aber noch nicht angekommen ist.",
   "Ehrlich gesagt: Zu genau dieser Übung gibt es keine Studien. Sie stammt aus der Praxis von Hypnotherapie, NLP und Gestaltarbeit. Verwandte Methoden, etwa Stuhlarbeit und das Umschreiben innerer Bilder, werden in der Psychotherapie eingesetzt und dort untersucht, allerdings mit Begleitung durch Fachleute (Pugh, 2017; Morina et al., 2017). Nutze die 3 Stühle deshalb als Ergänzung zu den vier Etappen, nicht als Ersatz.")], id="drei-stuehle"),
 a("**Für den akuten Moment:** Wird dein alter Satz plötzlich wieder laut, etwa vor einem wichtigen Gespräch oder nach einem Fehler, nutze den Abstand zu deinen Gedanken, den du aus Kapitel 4 kennst: die Pitching- oder die Einstein-Technik. Danach greifst du zu deinem neuen Satz oder deinem Wenn-dann-Plan.")],"lese":None}

abschluss = {"id":"abschluss","rubrik":"abschluss","titel":"Und danach?","bloecke":[
 a("Ein umgeschriebener Satz ist ein guter Anfang. Vielleicht wartet auf deiner Liste schon der nächste. Der Weg ist derselbe, und mit jedem Satz geht er dir leichter von der Hand."),
 a("Diese Übungen sind Impulse zur persönlichen Weiterentwicklung und ersetzen keine Therapie.")],"lese":None}

quellen = {"id":"quellen","rubrik":"quellen","header":"medien/bilder/rubrik/quellen.webp","titel":"Quellen & Hintergrund","bloecke":[
 q("Beck, J. S. (2011). *Cognitive behavior therapy: Basics and beyond* (2nd ed.). Guilford Press."),
 q("Bennett-Levy, J. (2003). Mechanisms of change in cognitive therapy: The case of automatic thought records and behavioural experiments. *Behavioural and Cognitive Psychotherapy, 31*(3), 261–277. "+doi("10.1017/S1352465803003035")),
 q("Bennett-Levy, J., Butler, G., Fennell, M., Hackmann, A., Mueller, M., & Westbrook, D. (Hrsg.) (2004). *Oxford guide to behavioural experiments in cognitive therapy*. Oxford University Press."),
 q("Flynn, M. K., & Bordieri, M. J. (2020). On the failure to replicate past findings regarding positive affirmations and self-esteem. *Journal of Contextual Behavioral Science, 16*, 49–61. "+doi("10.1016/j.jcbs.2020.03.003")),
 q("Gollwitzer, P. M., & Sheeran, P. (2006). Implementation intentions and goal achievement: A meta-analysis of effects and processes. *Advances in Experimental Social Psychology, 38*, 69–119. "+doi("10.1016/S0065-2601(06)38002-1")),
 q("Holmes, E. A., & Mathews, A. (2005). Mental imagery and emotion: A special relationship? *Emotion, 5*(4), 489–497. "+doi("10.1037/1528-3542.5.4.489")),
 q("Kolubinski, D. C., Frings, D., Nikčević, A. V., Lawrence, J. A., & Spada, M. M. (2018). A systematic review and meta-analysis of CBT interventions based on the Fennell model of low self-esteem. *Psychiatry Research, 267*, 296–305. "+doi("10.1016/j.psychres.2018.06.025")),
 q("Kross, E., Bruehlman-Senecal, E., Park, J., Burson, A., Dougherty, A., Shablack, H., Bremner, R., Moser, J., & Ayduk, O. (2014). Self-talk as a regulatory mechanism: How you do it matters. *Journal of Personality and Social Psychology, 106*(2), 304–324. "+doi("10.1037/a0035173")),
 q("Morina, N., Lancee, J., & Arntz, A. (2017). Imagery rescripting as a clinical intervention for aversive memories: A meta-analysis. *Journal of Behavior Therapy and Experimental Psychiatry, 55*, 6–15. "+doi("10.1016/j.jbtep.2016.11.003")),
 q("Padesky, C. A. (1994). Schema change processes in cognitive therapy. *Clinical Psychology & Psychotherapy, 1*(5), 267–278. "+doi("10.1002/cpp.5640010502")),
 q("Pugh, M. (2017). Chairwork in cognitive behavioural therapy: A narrative review. *Cognitive Therapy and Research, 41*(1), 16–30. "+doi("10.1007/s10608-016-9805-x")),
 q("Wood, J. V., Perunovic, W. Q. E., & Lee, J. W. (2009). Positive self-statements: Power for some, peril for others. *Psychological Science, 20*(7), 860–866. "+doi("10.1111/j.1467-9280.2009.02370.x"))],"lese":None}

d = {"schemaVersion":1,"id":"k06","slides":[einstieg,brainfact,werkzeug,mission,werkzeugkasten,abschluss,quellen]}
json.dump(d, open(sys.argv[1],"w",encoding="utf-8"), ensure_ascii=False, indent=1)
print("ok", len(d["slides"]))
