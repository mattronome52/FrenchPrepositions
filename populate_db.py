"""
Populate the flashcards database with French verb + preposition sentences.

Run once:  python populate_db.py
Re-run safely: existing data is cleared and replaced.

Columns: (verb_phrase, sentence, correct_prep, translation, verb_freq)
  verb_freq: 1=very frequent  2=frequent  3=sometimes  4=rarely
  correct_prep: 'à'  'de'  or  '' (no preposition)
  sentence: French sentence with __ where the preposition goes
"""

import database

# ---------------------------------------------------------------------------
# DATA
# Each tuple: (verb_phrase, sentence, correct_prep, translation, verb_freq)
# ---------------------------------------------------------------------------

CARDS = [

    # =========================================================
    # SECTION 1 — Verb  +  À  +  infinitive
    # =========================================================
    ("aider à faire qch",
     "Mon père m'a aidé __ faire mes devoirs.",
     "à", "My father helped me do my homework.", 2),

    ("apprendre à faire qch",
     "Il apprend __ jouer de la guitare.",
     "à", "He is learning to play guitar.", 1),

    ("arriver à faire qch",
     "Est-ce que tu arrives __ comprendre la leçon ?",
     "à", "Do you manage to understand the lesson?", 2),

    ("avoir à faire qch",
     "J'ai __ finir ce rapport avant demain.",
     "à", "I have to finish this report by tomorrow.", 1),

    ("avoir tendance à faire qch",
     "Elle a tendance __ arriver en retard.",
     "à", "She tends to arrive late.", 2),

    ("chercher à faire qch",
     "Il cherche __ comprendre le problème.",
     "à", "He is trying to understand the problem.", 2),

    ("commencer à faire qch",
     "Il commence __ faire froid dehors.",
     "à", "It is starting to get cold outside.", 1),

    ("continuer à faire qch",
     "Elle continue __ travailler malgré la fatigue.",
     "à", "She continues to work despite the fatigue.", 1),

    ("consentir à faire qch",
     "Il a consenti __ partir plus tôt.",
     "à", "He agreed to leave earlier.", 3),

    ("se décider à faire qch",
     "Il s'est enfin décidé __ partir.",
     "à", "He finally made up his mind to leave.", 2),

    ("encourager qqun à faire qch",
     "Elle m'encourage __ étudier le français.",
     "à", "She encourages me to study French.", 2),

    ("s'habituer à faire qch",
     "Je m'habitue __ me lever tôt.",
     "à", "I am getting used to getting up early.", 2),

    ("hésiter à faire qch",
     "Il hésite __ répondre à la question.",
     "à", "He hesitates to answer the question.", 2),

    ("inviter qqun à faire qch",
     "Il m'a invité __ dîner chez lui.",
     "à", "He invited me to have dinner at his place.", 2),

    ("se mettre à faire qch",
     "Elle s'est mise __ pleurer.",
     "à", "She started to cry.", 1),

    ("obliger qqun à faire qch",
     "Le professeur nous oblige __ faire les devoirs.",
     "à", "The teacher forces us to do homework.", 2),

    ("parvenir à faire qch",
     "Elle est parvenue __ résoudre le problème.",
     "à", "She managed to solve the problem.", 3),

    ("passer du temps à faire qch",
     "Il passe son temps __ lire des romans.",
     "à", "He spends his time reading novels.", 2),

    ("perdre du temps à faire qch",
     "Il perd son temps __ regarder la télévision.",
     "à", "He wastes his time watching television.", 2),

    ("persister à faire qch",
     "Elle persiste __ nier les faits.",
     "à", "She persists in denying the facts.", 3),

    ("pousser qqun à faire qch",
     "Ses amis l'ont poussé __ essayer.",
     "à", "His friends pushed him to try.", 2),

    ("se préparer à faire qch",
     "Elle se prépare __ partir en voyage.",
     "à", "She is preparing to go on a trip.", 2),

    ("recommencer à faire qch",
     "Il a recommencé __ neiger ce matin.",
     "à", "It started snowing again this morning.", 2),

    ("renoncer à faire qch",
     "Il a renoncé __ fumer après des années.",
     "à", "He gave up smoking after years.", 3),

    ("résister à faire qch",
     "Il résiste __ manger des sucreries.",
     "à", "He resists eating sweets.", 3),

    ("réussir à faire qch",
     "Elle a réussi __ terminer le projet.",
     "à", "She succeeded in finishing the project.", 2),

    ("servir à faire qch",
     "Ce couteau sert __ couper le pain.",
     "à", "This knife is used to cut bread.", 2),

    ("tenir à faire qch",
     "Je tiens __ te remercier personnellement.",
     "à", "I insist on thanking you personally.", 2),

    ("s'amuser à faire qch",
     "Les enfants s'amusent __ jouer dans le jardin.",
     "à", "The children have fun playing in the garden.", 2),

    ("s'attendre à faire qch",
     "Je ne m'attendais pas __ le voir ici.",
     "à", "I did not expect to see him here.", 2),

    ("s'autoriser à faire qch",
     "Il s'autorise __ prendre une pause.",
     "à", "He allows himself to take a break.", 3),

    ("s'obstiner à faire qch",
     "Il s'obstine __ refuser toute aide.",
     "à", "He insists on refusing all help.", 3),

    # =========================================================
    # SECTION 2 — Verb  +  À  +  person / thing
    # =========================================================
    ("acheter qch à qqun",
     "J'ai acheté un cadeau __ Marie pour son anniversaire.",
     "à", "I bought a gift for Marie for her birthday.", 1),

    ("arracher qch à qqun",
     "Il a arraché le jouet __ l'enfant.",
     "à", "He tore the toy away from the child.", 3),

    ("conseiller à qqun",
     "Le médecin a conseillé __ Pierre de se reposer.",
     "à", "The doctor advised Pierre to rest.", 2),

    ("demander à qqun",
     "J'ai demandé __ Paul quel était son livre préféré.",
     "à", "I asked Paul what his favorite book was.", 1),

    ("défendre à qqun",
     "Le règlement défend __ tous de fumer ici.",
     "à", "The rules forbid everyone from smoking here.", 2),

    ("désobéir à qqun",
     "L'enfant a désobéi __ ses parents.",
     "à", "The child disobeyed his parents.", 3),

    ("dire à qqun",
     "Il a dit __ son ami qu'il serait en retard.",
     "à", "He told his friend that he would be late.", 1),

    ("donner qch à qqun",
     "Elle a donné un livre __ son frère.",
     "à", "She gave a book to her brother.", 1),

    ("écrire à qqun",
     "J'écris une lettre __ ma grand-mère.",
     "à", "I am writing a letter to my grandmother.", 1),

    ("emprunter qch à qqun",
     "J'ai emprunté ce livre __ Pierre.",
     "à", "I borrowed this book from Pierre.", 2),

    ("envoyer qch à qqun",
     "Il a envoyé un message __ sa mère.",
     "à", "He sent a message to his mother.", 1),

    ("être à qqun",
     "Ce livre est __ Marie.",
     "à", "This book belongs to Marie.", 1),

    ("faire attention à qqun/qch",
     "Fais attention __ la voiture !",
     "à", "Watch out for the car!", 1),

    ("goûter à qch",
     "Les enfants ont goûté __ la confiture.",
     "à", "The children tasted the jam.", 3),

    ("s'habituer à qqun",
     "Elle s'est habituée __ son nouveau collègue.",
     "à", "She got used to her new colleague.", 2),

    ("interdire à qqun",
     "On a interdit __ tous les élèves de sortir.",
     "à", "All students were forbidden from going out.", 2),

    ("s'intéresser à qqun/qch",
     "Il s'intéresse beaucoup __ la musique classique.",
     "à", "He is very interested in classical music.", 2),

    ("jouer à qch",
     "Les enfants jouent __ cache-cache.",
     "à", "The children are playing hide-and-seek.", 1),

    ("obéir à qqun",
     "Le chien obéit toujours __ son maître.",
     "à", "The dog always obeys its owner.", 2),

    ("s'opposer à qqun/qch",
     "Elle s'oppose __ cette nouvelle loi.",
     "à", "She is opposed to this new law.", 2),

    ("ordonner à qqun",
     "Le général a ordonné __ ses soldats d'avancer.",
     "à", "The general ordered his soldiers to advance.", 2),

    ("pardonner à qqun",
     "Elle a pardonné __ son ami.",
     "à", "She forgave her friend.", 2),

    ("parler à qqun",
     "Il parle __ son professeur après le cours.",
     "à", "He speaks to his teacher after class.", 1),

    ("penser à qqun/qch",
     "Je pense souvent __ mes amis d'enfance.",
     "à", "I often think about my childhood friends.", 1),

    ("permettre à qqun",
     "Ce billet permet __ tous d'entrer.",
     "à", "This ticket allows everyone to enter.", 2),

    ("plaire à qqun",
     "Ce film plaît __ tout le monde.",
     "à", "This film pleases everyone.", 2),

    ("promettre à qqun",
     "Il a promis __ sa mère de rentrer tôt.",
     "à", "He promised his mother to come home early.", 2),

    ("réfléchir à qch",
     "Il réfléchit __ la meilleure solution.",
     "à", "He is thinking about the best solution.", 2),

    ("répondre à qqun/qch",
     "Elle répond toujours __ ses lettres.",
     "à", "She always answers her letters.", 1),

    ("résister à qqun/qch",
     "Il est difficile de résister __ la tentation.",
     "à", "It is difficult to resist temptation.", 2),

    ("ressembler à qqun",
     "Cette fille ressemble beaucoup __ sa mère.",
     "à", "This girl looks a lot like her mother.", 2),

    ("réussir à qch",
     "Il a réussi __ l'examen avec mention.",
     "à", "He passed the exam with honors.", 2),

    ("serrer la main à qqun",
     "Il a serré la main __ tous les invités.",
     "à", "He shook hands with all the guests.", 2),

    ("téléphoner à qqun",
     "Elle téléphone __ sa mère tous les soirs.",
     "à", "She calls her mother every evening.", 1),

    ("voler qch à qqun",
     "Quelqu'un a volé son vélo __ Marie.",
     "à", "Someone stole Marie's bicycle from her.", 2),

    ("profiter à qqun",
     "Ce repos a profité __ tout le monde.",
     "à", "This rest benefited everyone.", 3),

    # =========================================================
    # SECTION 3 — Verb  +  DE  +  infinitive
    # =========================================================
    ("accepter de faire qch",
     "Il a accepté __ partir tôt.",
     "de", "He agreed to leave early.", 2),

    ("accuser qqun de faire qch",
     "Elle l'a accusé __ mentir.",
     "de", "She accused him of lying.", 2),

    ("arrêter de faire qch",
     "Il a arrêté __ fumer il y a un an.",
     "de", "He stopped smoking a year ago.", 1),

    ("avoir peur de faire qch",
     "Elle a peur __ parler en public.",
     "de", "She is afraid of speaking in public.", 1),

    ("avoir envie de faire qch",
     "J'ai envie __ manger une glace.",
     "de", "I feel like eating an ice cream.", 1),

    ("avoir besoin de faire qch",
     "Il a besoin __ dormir davantage.",
     "de", "He needs to sleep more.", 1),

    ("avoir l'air de faire qch",
     "Il a l'air __ comprendre la leçon.",
     "de", "He seems to understand the lesson.", 2),

    ("avoir l'intention de faire qch",
     "Elle a l'intention __ partir demain.",
     "de", "She intends to leave tomorrow.", 2),

    ("avoir raison de faire qch",
     "Tu as raison __ partir maintenant.",
     "de", "You are right to leave now.", 2),

    ("avoir tort de faire qch",
     "Tu as tort __ refuser cette offre.",
     "de", "You are wrong to refuse this offer.", 2),

    ("cesser de faire qch",
     "Il a cessé __ fumer.",
     "de", "He stopped smoking.", 2),

    ("choisir de faire qch",
     "Elle a choisi __ rester à la maison.",
     "de", "She chose to stay at home.", 2),

    ("commander à qqun de faire qch",
     "Il leur a commandé __ avancer.",
     "de", "He ordered them to advance.", 3),

    ("conseiller de faire qch",
     "Le médecin lui a conseillé __ se reposer.",
     "de", "The doctor advised him to rest.", 2),

    ("continuer de faire qch",
     "Il continue __ travailler malgré la fatigue.",
     "de", "He continues to work despite the fatigue.", 2),

    ("craindre de faire qch",
     "Elle craint __ faire des erreurs.",
     "de", "She is afraid of making mistakes.", 3),

    ("décider de faire qch",
     "Il a décidé __ quitter son emploi.",
     "de", "He decided to quit his job.", 1),

    ("défendre à qqun de faire qch",
     "Elle lui a défendu __ sortir le soir.",
     "de", "She forbade him from going out in the evening.", 2),

    ("demander à qqun de faire qch",
     "Il a demandé à son ami __ l'aider.",
     "de", "He asked his friend to help him.", 1),

    ("se dépêcher de faire qch",
     "Elle se dépêche __ finir ses devoirs.",
     "de", "She hurries to finish her homework.", 2),

    ("dire à qqun de faire qch",
     "Il lui a dit __ se taire.",
     "de", "He told him to be quiet.", 1),

    ("empêcher qqun de faire qch",
     "La pluie nous a empêchés __ sortir.",
     "de", "The rain prevented us from going out.", 2),

    ("essayer de faire qch",
     "Il essaie __ comprendre la grammaire française.",
     "de", "He is trying to understand French grammar.", 1),

    ("s'excuser de faire qch",
     "Il s'est excusé __ être en retard.",
     "de", "He apologized for being late.", 2),

    ("finir de faire qch",
     "Elle vient de finir __ manger.",
     "de", "She just finished eating.", 1),

    ("manquer de faire qch",
     "Il a manqué __ faire une erreur.",
     "de", "He nearly made a mistake.", 3),

    ("mériter de faire qch",
     "Il mérite __ réussir après tant d'efforts.",
     "de", "He deserves to succeed after so much effort.", 3),

    ("offrir de faire qch",
     "Elle a offert __ l'aider.",
     "de", "She offered to help him.", 2),

    ("oublier de faire qch",
     "Il a oublié __ fermer la porte.",
     "de", "He forgot to close the door.", 1),

    ("parler de faire qch",
     "Ils parlent __ partir en vacances.",
     "de", "They are talking about going on vacation.", 1),

    ("se permettre de faire qch",
     "Elle ne peut pas se permettre __ prendre un taxi.",
     "de", "She cannot afford to take a taxi.", 2),

    ("se plaindre de faire qch",
     "Il se plaint toujours __ travailler trop.",
     "de", "He always complains about working too much.", 2),

    ("promettre de faire qch",
     "Il a promis __ revenir demain.",
     "de", "He promised to come back tomorrow.", 2),

    ("proposer de faire qch",
     "Elle a proposé __ conduire.",
     "de", "She suggested driving.", 2),

    ("refuser de faire qch",
     "Il a refusé __ répondre à la question.",
     "de", "He refused to answer the question.", 1),

    ("regretter de faire qch",
     "Il regrette __ avoir dit ça.",
     "de", "He regrets having said that.", 2),

    ("remercier de faire qch",
     "Je vous remercie __ m'avoir aidé.",
     "de", "I thank you for having helped me.", 2),

    ("rêver de faire qch",
     "Elle rêve __ voyager autour du monde.",
     "de", "She dreams of traveling around the world.", 2),

    ("risquer de faire qch",
     "Il risque __ être en retard.",
     "de", "He risks being late.", 2),

    ("s'assurer de faire qch",
     "Il s'est assuré __ fermer la porte.",
     "de", "He made sure to close the door.", 3),

    ("se souvenir de faire qch",
     "Elle se souvient toujours __ envoyer ses remerciements.",
     "de", "She always remembers to send her thank-yous.", 2),

    ("supplier qqun de faire qch",
     "Elle l'a supplié __ rester.",
     "de", "She begged him to stay.", 3),

    ("venir de faire qch",
     "Il vient __ partir.",
     "de", "He has just left.", 1),

    ("se contenter de faire qch",
     "Il se contente __ regarder.",
     "de", "He contents himself with watching.", 3),

    ("convaincre qqun de faire qch",
     "Elle m'a convaincu __ essayer.",
     "de", "She convinced me to try.", 2),

    ("s'efforcer de faire qch",
     "Il s'efforce __ parler clairement.",
     "de", "He tries hard to speak clearly.", 3),

    ("envisager de faire qch",
     "Ils envisagent __ déménager à Paris.",
     "de", "They are considering moving to Paris.", 3),

    ("éviter de faire qch",
     "Elle évite __ parler en public.",
     "de", "She avoids speaking in public.", 2),

    ("faire semblant de faire qch",
     "Il fait semblant __ dormir.",
     "de", "He pretends to be sleeping.", 2),

    ("feindre de faire qch",
     "Elle feint __ ne pas comprendre.",
     "de", "She feigns not understanding.", 3),

    ("interdire à qqun de faire qch",
     "Le médecin lui a interdit __ fumer.",
     "de", "The doctor forbade him from smoking.", 2),

    ("jurer de faire qch",
     "Il a juré __ revenir.",
     "de", "He swore to come back.", 3),

    ("menacer qqun de faire qch",
     "Il l'a menacé __ partir sans lui.",
     "de", "He threatened to leave without him.", 3),

    ("persuader qqun de faire qch",
     "Elle l'a persuadé __ rester.",
     "de", "She persuaded him to stay.", 2),

    ("prévoir de faire qch",
     "Ils prévoient __ partir la semaine prochaine.",
     "de", "They plan to leave next week.", 2),

    ("projeter de faire qch",
     "Elle projette __ ouvrir un restaurant.",
     "de", "She plans to open a restaurant.", 3),

    ("reprocher à qqun de faire qch",
     "Elle lui reproche __ mentir.",
     "de", "She reproaches him for lying.", 3),

    ("soupçonner qqun de faire qch",
     "La police le soupçonne __ mentir.",
     "de", "The police suspect him of lying.", 3),

    ("suggérer à qqun de faire qch",
     "Elle lui a suggéré __ prendre des vacances.",
     "de", "She suggested he take a vacation.", 2),

    ("tâcher de faire qch",
     "Il tâche __ arriver à l'heure.",
     "de", "He tries to arrive on time.", 3),

    ("tenter de faire qch",
     "Elle tente __ apprendre le japonais.",
     "de", "She is attempting to learn Japanese.", 3),

    # =========================================================
    # SECTION 4 — Verb  +  DE  +  person / thing
    # =========================================================
    ("s'approcher de qqun/qch",
     "Elle s'approche doucement __ l'enfant.",
     "de", "She approaches the child gently.", 2),

    ("s'apercevoir de qch",
     "Il s'est aperçu __ son erreur.",
     "de", "He noticed his mistake.", 3),

    ("avoir besoin de qqun/qch",
     "Elle a besoin __ son ami en ce moment.",
     "de", "She needs her friend right now.", 1),

    ("avoir peur de qqun/qch",
     "Il a peur __ les araignées.",
     "de", "He is afraid of spiders.", 1),

    ("avoir envie de qch",
     "J'ai envie __ une tasse de café.",
     "de", "I feel like a cup of coffee.", 1),

    ("changer de qch",
     "Elle a changé __ robe pour la soirée.",
     "de", "She changed her dress for the evening.", 2),

    ("dépendre de qqun/qch",
     "Le résultat dépend __ tes efforts.",
     "de", "The result depends on your efforts.", 2),

    ("douter de qqun/qch",
     "Il doute __ ses propres capacités.",
     "de", "He doubts his own abilities.", 3),

    ("être responsable de qqun/qch",
     "Il est responsable __ cette erreur.",
     "de", "He is responsible for this mistake.", 2),

    ("hériter de qqun/qch",
     "Elle a hérité __ la fortune de son oncle.",
     "de", "She inherited her uncle's fortune.", 3),

    ("jouer de qch",
     "Il joue __ la guitare depuis dix ans.",
     "de", "He has been playing guitar for ten years.", 1),

    ("manquer de qch",
     "Il manque __ confiance en lui.",
     "de", "He lacks self-confidence.", 2),

    ("se méfier de qqun/qch",
     "Il faut se méfier __ cette personne.",
     "de", "One must beware of this person.", 3),

    ("se moquer de qqun/qch",
     "Les élèves se moquent __ Pierre.",
     "de", "The students make fun of Pierre.", 2),

    ("s'occuper de qqun/qch",
     "Elle s'occupe __ son petit frère.",
     "de", "She is taking care of her little brother.", 1),

    ("parler de qqun/qch",
     "Il parle souvent __ ses vacances.",
     "de", "He often talks about his vacations.", 1),

    ("partir de qch",
     "Le train part __ Paris à midi.",
     "de", "The train leaves Paris at noon.", 1),

    ("se passer de qqun/qch",
     "Il ne peut pas se passer __ son téléphone.",
     "de", "He cannot do without his phone.", 3),

    ("penser de qqun/qch",
     "Que penses-tu __ ce film ?",
     "de", "What do you think of this film?", 1),

    ("se plaindre de qqun/qch",
     "Il se plaint toujours __ la chaleur.",
     "de", "He always complains about the heat.", 2),

    ("profiter de qqun/qch",
     "Elle profite __ ses vacances pour se reposer.",
     "de", "She takes advantage of her vacation to rest.", 2),

    ("rêver de qqun/qch",
     "Il rêve __ une grande maison.",
     "de", "He dreams of a big house.", 2),

    ("rire de qqun/qch",
     "Ne ris pas __ lui !",
     "de", "Don't laugh at him!", 2),

    ("se servir de qch",
     "Il se sert __ un marteau pour clouer.",
     "de", "He uses a hammer to nail.", 2),

    ("se souvenir de qqun/qch",
     "Elle se souvient bien __ ses années d'école.",
     "de", "She clearly remembers her school years.", 2),

    ("se tromper de qch",
     "Il s'est trompé __ chemin.",
     "de", "He took the wrong road.", 2),

    # =========================================================
    # SECTION 5 — Verb  +  NO PREPOSITION  (direct infinitive)
    # =========================================================
    ("adorer faire qch",
     "J'adore __ danser le week-end.",
     "", "I love dancing on weekends.", 1),

    ("aimer faire qch",
     "Elle aime __ lire des romans policiers.",
     "", "She likes reading detective novels.", 1),

    ("aimer mieux faire qch",
     "Il aime mieux __ rester à la maison.",
     "", "He would rather stay at home.", 2),

    ("aller faire qch",
     "Je vais __ faire les courses.",
     "", "I am going to do the shopping.", 1),

    ("avouer faire qch",
     "Il a avoué __ mentir.",
     "", "He admitted to lying.", 2),

    ("compter faire qch",
     "Elle compte __ partir demain.",
     "", "She intends to leave tomorrow.", 2),

    ("désirer faire qch",
     "Elle désire __ voyager en Asie.",
     "", "She wishes to travel to Asia.", 2),

    ("détester faire qch",
     "Il déteste __ faire la vaisselle.",
     "", "He hates doing the dishes.", 1),

    ("devoir faire qch",
     "Tu dois __ finir tes devoirs avant de jouer.",
     "", "You must finish your homework before playing.", 1),

    ("écouter qqun faire qch",
     "J'écoute les oiseaux __ chanter le matin.",
     "", "I listen to the birds singing in the morning.", 1),

    ("emmener qqun faire qch",
     "Elle emmène ses enfants __ jouer au parc.",
     "", "She takes her children to play in the park.", 2),

    ("envoyer qqun faire qch",
     "Il envoie son fils __ chercher du pain.",
     "", "He sends his son to get some bread.", 2),

    ("espérer faire qch",
     "Elle espère __ réussir à l'examen.",
     "", "She hopes to pass the exam.", 1),

    ("être censé faire qch",
     "Il est censé __ arriver à midi.",
     "", "He is supposed to arrive at noon.", 2),

    ("faire faire qch",
     "Elle fait __ réparer sa voiture.",
     "", "She is having her car repaired.", 2),

    ("laisser faire qch",
     "Il laisse les enfants __ jouer dehors.",
     "", "He lets the children play outside.", 2),

    ("oser faire qch",
     "Elle ose __ dire ce qu'elle pense.",
     "", "She dares to say what she thinks.", 2),

    ("paraître faire qch",
     "Il paraît __ comprendre la situation.",
     "", "He seems to understand the situation.", 3),

    ("penser faire qch",
     "Elle pense __ acheter une nouvelle voiture.",
     "", "She is thinking of buying a new car.", 2),

    ("pouvoir faire qch",
     "Il peut __ jouer du piano depuis l'âge de cinq ans.",
     "", "He has been able to play piano since the age of five.", 1),

    ("préférer faire qch",
     "Elle préfère __ marcher plutôt que prendre le bus.",
     "", "She prefers to walk rather than take the bus.", 1),

    ("prétendre faire qch",
     "Il prétend __ tout savoir.",
     "", "He pretends to know everything.", 2),

    ("regarder qqun faire qch",
     "Elle regarde les enfants __ jouer dans le jardin.",
     "", "She watches the children play in the garden.", 1),

    ("savoir faire qch",
     "Il sait __ cuisiner des plats français.",
     "", "He knows how to cook French dishes.", 1),

    ("sembler faire qch",
     "Elle semble __ apprécier la musique.",
     "", "She seems to enjoy music.", 2),

    ("souhaiter faire qch",
     "Il souhaite __ voyager au Japon.",
     "", "He wishes to travel to Japan.", 2),

    ("venir faire qch",
     "Elle vient __ travailler en vélo.",
     "", "She comes to work by bicycle.", 1),

    ("vouloir faire qch",
     "Il veut __ apprendre le chinois.",
     "", "He wants to learn Chinese.", 1),

    ("il faut faire qch",
     "Il faut __ partir maintenant.",
     "", "One must leave now.", 1),

    ("courir faire qch",
     "Il court __ acheter du pain avant la fermeture.",
     "", "He runs to buy bread before closing time.", 3),
]


# ---------------------------------------------------------------------------
# LOAD
# ---------------------------------------------------------------------------

def populate():
    database.init_db()

    conn = database.get_db()
    conn.execute('DELETE FROM cards')

    conn.executemany(
        'INSERT INTO cards (verb_phrase, sentence, correct_prep, translation, verb_freq) '
        'VALUES (?, ?, ?, ?, ?)',
        CARDS
    )
    conn.commit()
    n = conn.execute('SELECT COUNT(*) FROM cards').fetchone()[0]
    conn.close()
    print(f"Database populated with {n} cards.")


if __name__ == '__main__':
    populate()
