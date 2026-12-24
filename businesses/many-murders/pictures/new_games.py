"""The five games of December 2026: scenes, outfits, and two people per character.

OUTFITS is the reference for the costume texts in the app: both pictures of a
character wear the same clothes. No row describes a real person.
"""

COLOUR = "rich natural colour, fine film grain"

SCENES = {
    "sirens-share": (
        "the great cabin of a pirate ship at anchor off Nassau, set in 1718, with authentic early eighteenth-century costume",
        "dark timber walls, a stern window with dusk light over the sea, brass lanterns, a table with charts and gold coins and a plank floor",
        "a large-format film camera at eye level, lantern light and one soft flash, " + COLOUR,
    ),
    "perdition": (
        "a saloon in a silver-mining town in Arizona, set in 1881, with authentic period costume",
        "a carved mahogany bar with bottles and a long mirror, oil lamps, an upright piano, amber evening light through dusty windows and a worn plank floor",
        "a large-format film camera at eye level, oil-lamp light and one soft flash, " + COLOUR,
    ),
    "butler": (
        "the present day in the living room of a billionaire's villa on a private island",
        "tall glass walls open to a sunset sea, pale stone, low cream sofas, a sculptural floor lamp and a polished stone floor",
        "a modern medium-format camera at eye level, golden evening light and one soft flash, crisp natural colour, very fine grain",
    ),
    "heartbeat": (
        "the ballroom of a decaying palace in Venice at night, set in 1899, with authentic late Victorian evening dress",
        "faded crimson silk walls, a tarnished gilt mirror, tall candelabra with many candles, a window onto a misty canal and a worn marble floor",
        "a large-format film camera at eye level, candlelight and one soft flash, deep shadows, " + COLOUR,
    ),
    "double-agent": (
        "1965 in the private salon of a grand casino in Monte Carlo",
        "ivory and gold panelling, a roulette table with green baize, a crystal chandelier, a window with the lights of the harbour and a patterned blue carpet",
        "1965 colour slide film with a medium-format camera at eye level, warm chandelier light and one soft flash, " + COLOUR,
    ),
}

# (pose, outfit)
OUTFITS = {
    ("sirens-share", "marisol"): ("one boot on a sea chest, hand resting on the hilt of a sheathed cutlass, a commanding half-smile, unmistakably feminine and glamorous", "long fitted oxblood-red captain's coat with gold braid and brass buttons worn open, ivory linen shirt with lace cuffs, black corseted waistcoat, wide leather belt with a sheathed cutlass, black breeches, tall black leather boots, a red silk scarf at the neck, black tricorn hat with a dark plume, gold hoop earrings"),
    ("sirens-share", "tomas"): ("arms folded, weighing up the viewer", "midnight-blue sleeveless waistcoat over a loose white linen shirt with rolled sleeves, a red sash at the waist, a ring of brass keys and a leather ledger under one arm, brown breeches, brown knee boots, a knotted red scarf at the neck"),
    ("sirens-share", "quill"): ("wiping a small brass spyglass lens with a cloth, an amused sidelong look", "fitted bottle-green long coat, cream waistcoat and white cravat slightly undone, small round spectacles, black breeches, white stockings, black buckled shoes, a worn leather surgeon's roll tucked under one arm"),
    ("sirens-share", "belle"): ("one hand on her hip, the other raising a pewter tankard, laughing", "emerald green off-the-shoulder gown of 1718 with a laced black bodice and full skirt looped up at one side, white ruffled chemise sleeves, coral necklace, gold rings on several fingers, black heeled buckled shoes"),
    ("sirens-share", "nell"): ("leaning against the table edge, arms loosely crossed, a teasing look", "fitted tan leather bodice over a loose cream shirt slipping off one shoulder, blue-and-white striped wide sailor trousers cropped at the calf, a coil of thin rope and scissors at the belt, a small brown felt hat with a large steel sail needle stuck through the band, flat brown leather shoes"),
    ("sirens-share", "jack"): ("one hand on the back of a chair, a reckless grin", "open-necked white shirt with full sleeves, fitted dark brown leather jerkin, sand-coloured breeches, a teal sash, tall worn brown boots, a leather cord necklace with a silver coin, one small gold earring, a small gold compass hanging on a chain from his belt"),
    ("sirens-share", "alonso"): ("standing very straight in spite of a loose rope around his wrists, proud and unbroken", "elegant black velvet Spanish nobleman's coat with silver embroidery, white lace collar and cuffs a little torn, a red sash across the chest, black breeches, black stockings, black silver-buckled shoes"),
    ("sirens-share", "zephyrine"): ("fanning out a hand of old painted cards with plain backs, looking straight through the viewer", "layered violet and gold silk skirts, a black laced bodice over a white chemise, a fringed golden shawl falling from one shoulder, a violet headwrap with a brooch, many bracelets and necklaces, soft gold slippers"),

    ("perdition", "lola"): ("one elbow on the bar, a black feather fan half open, daring the viewer", "ruby-red satin saloon gown of 1881 with a corseted bodice, black lace trim and a skirt hitched up at the front over black ruffled petticoats, black lace fingerless gloves, a black feather in her upswept hair, garnet choker, black buttoned heeled boots"),
    ("perdition", "wade"): ("both bare hands resting in plain view on his belt buckle, all ten fingers visible, steady unhurried stare", "long black frock coat open over a charcoal waistcoat, white shirt, black string tie, a plain five-pointed silver star on the lapel, leather gun belt with a holstered revolver, no gloves, dark trousers, dusty black boots with spurs, a black wide-brimmed hat"),
    ("perdition", "cass"): ("sitting back against the table edge while standing, four playing cards fanned at her chin, a poker player's smile", "fitted emerald brocade waistcoat over a white high-collared blouse, black ribbon tie, slim black riding skirt open over boots, black tailored jacket over one shoulder, a flat black gambler's hat, a gold watch chain, tall black laced boots"),
    ("perdition", "doc"): ("leaning on a silver-topped cane, one eyebrow up, a whisky glass in his other hand", "dove-grey three-piece suit of 1881, burgundy silk waistcoat and cravat with a pearl pin, a small black leather doctor's bag at his feet, a tiny round peppermint tin in the waistcoat pocket, polished black ankle boots"),
    ("perdition", "josie"): ("turning toward the viewer with one gloved hand at her throat, sweetly dangerous", "festive rose-pink silk bustle party gown of 1881 with a tightly fitted bodice and lace at the neckline, cream lace gloves, a small tilted hat with violets, a diamond necklace, a closed lace parasol, ivory heeled shoes at the hem"),
    ("perdition", "stone"): ("a black book held against his chest, head slightly lowered, burning eyes", "long severe black preacher's coat, black waistcoat, white shirt with a plain white collar band, black flat-crowned hat held in one hand, black trousers, worn black boots, a small wooden cross on a cord"),
    ("perdition", "kid"): ("hip cocked, tipping his hat back with one finger, a cocky grin", "tan suede jacket with fringes, faded blue shirt, red neckerchief, brown leather waistcoat, a low-slung gun belt with a holstered revolver, dark denim trousers, brown leather boots, a light brown cowboy hat"),
    ("perdition", "adelaide"): ("a pencil poised over a small notebook, sharp knowing look", "tailored navy-blue walking suit of 1881 with a fitted jacket and draped skirt, white high-necked blouse with a cameo, ink-stained white cuffs, small gold spectacles, a neat straw boater hat, black laced boots"),

    ("butler", "magnus"): ("arms open as if presenting the horizon, a visionary's grin", "slim midnight-blue velvet dinner jacket over a fine black roll-neck, black tailored trousers, a small silver crescent-moon lapel pin, a chunky steel watch, gleaming black boots"),
    ("butler", "theo"): ("hands in his pockets, watchful, a polite smile that does not reach his eyes", "perfectly cut pale grey suit over a plain white T-shirt, spotless white trainers, a slim black smart ring, thin black-rimmed glasses, a black phone in one hand"),
    ("butler", "bruno"): ("one hand checking his watch, a broad conqueror's smile", "fitted cream linen suit with an open-collared black shirt, a burnt-orange silk pocket square, tan leather loafers, a gold watch, dark sunglasses hooked in the shirt"),
    ("butler", "indigo"): ("shoulders back, chin over one shoulder, a stage star caught between two songs", "floor-length indigo-blue sequinned gown with one long sleeve and a slit to the knee, silver ankle-strap heels, long silver earrings, indigo nail varnish, natural nude lips without red lipstick"),
    ("butler", "bibi"): ("one hand on her hip, phone lifted as if about to film the viewer", "sculpted rose-gold satin midi dress with a draped neckline, a cream faux-fur jacket slipping off one shoulder, oversized gold earrings, nude pointed stilettos, a phone in a sparkling rhinestone case without any logo, glossy cherry-red lipstick"),
    ("butler", "margot"): ("a slim black folder held against her side, a look that ends conversations", "razor-sharp white tuxedo suit with a deep but tasteful lapel, black silk camisole, slim white trousers, a gold pen in the breast pocket, black patent stilettos, red lipstick"),
    ("butler", "casimir"): ("one hand on his lapel, an aristocrat's lazy smile", "black dinner jacket with a scarlet sash worn across a white dress shirt, an invented gold star-shaped order on the chest, black bow tie, a signet ring, black velvet slippers with gold embroidery"),
    ("butler", "juniper"): ("weight on one leg, palms lightly together, serene with a hint of mischief", "flowing sage-green linen jumpsuit with a wrapped waist, layers of crystal and wooden bead necklaces, a long cream linen kaftan coat, a bare face without make-up, gold sandals, stacked thin bracelets"),

    ("heartbeat", "contessa"): ("one bare hand extended as if to be kissed, a slow bewitching smile", "blood-red silk velvet evening gown of 1899 with a corseted bodice and a long train, bare hands without gloves, a black lace collar with a large ruby, a black fan, black satin shoes at the hem, deep red lipstick"),
    ("heartbeat", "sebastian"): ("leaning on a silver-headed cane, bored, beautiful and dangerous", "black tailcoat of 1899, ivory brocade waistcoat, white shirt with a high wing collar, ivory silk cravat, a black opera cloak lined in crimson satin, white evening gloves, black patent shoes"),
    ("heartbeat", "ines"): ("one hand on the hilt of a slender rapier held point down, unafraid", "fitted black military-style jacket with silver frogging, a white high-collared blouse, a black silk riding skirt open at the front over black trousers, tall black boots, a black lace mantilla falling from a silver comb, a slender rapier, bare hands without gloves"),
    ("heartbeat", "anselm"): ("head tilted, one hand closing around an old silver cross on a chain, a haunted smile", "long black cassock-like coat with many small buttons left open at the throat, no clerical collar, a dark red silk scarf, a silver cross on a long chain, bare hands without gloves, black trousers, black boots"),
    ("heartbeat", "viktor"): ("standing like a statue, one gloved hand drawing back the edge of his cape, commanding", "floor-length black velvet cape with a dramatic high stand-up collar and dark crimson lining, black tailcoat, black brocade waistcoat, white shirt, a large antique gold medallion on a dark red ribbon at the chest, black leather gloves, black trousers, tall polished black boots"),
    ("heartbeat", "odette"): ("one hand holding a gold and black Venetian carnival half-mask on a stick just below her chin, face fully visible, eyes locked on the viewer", "midnight-black beaded evening gown of 1899 with a fitted bodice and sheer beaded sleeves, long white opera gloves, a diamond-like tiara, a black ostrich-feather stole, black satin heels at the hem"),
    ("heartbeat", "cosimo"): ("raising a small amber glass bottle to the candlelight, savouring it", "plum velvet smoking jacket with quilted satin lapels, gold paisley waistcoat, a loosely knotted cream silk cravat, dark grey trousers, black velvet slippers, a small amber glass perfume bottle, bare hands without gloves"),
    ("heartbeat", "isolde"): ("a large old leather book held in her arms, peering over her glasses with a secretive smile", "high-necked deep green velvet dress of 1899 with a fitted bodice, narrow waist and long sleeves, a gold chain with a small key, tiny gold spectacles, bare hands without gloves, black buttoned boots at the hem"),

    ("double-agent", "constance"): ("very upright, a cigarette case closed in one hand, one eyebrow raised", "impeccably tailored ivory wool skirt suit of 1965 with a knee-length skirt, black silk blouse, a three-strand pearl necklace, a long black satin evening cloak over her shoulders, short black gloves, black court shoes"),
    ("double-agent", "rafe"): ("one hand adjusting his cuff, a disarming crooked smile", "slim white dinner jacket, black trousers, white dress shirt, black bow tie, a dark red carnation in the lapel, a steel watch, polished black shoes"),
    ("double-agent", "natalia"): ("a dancer's poise, one foot turned out, looking back over her shoulder", "floor-length silver lamé column gown with an open back, long white gloves, a white fur stole at the elbows, crystal drop earrings, silver heels"),
    ("double-agent", "otto"): ("holding up a fountain pen as if it might explode, delighted with himself", "brown checked wool jacket with bulging pockets, mustard waistcoat, white shirt, crooked green bow tie, thick tortoiseshell glasses, dark brown trousers, brown brogues"),
    ("double-agent", "camille"): ("lowering a pair of reading glasses, a quiet smile that knows the password", "fitted black mod shift dress of 1965 to the knee with a white collar and cuffs, black-and-white block-heeled shoes, a small red leather notebook, a thin red hair band, sheer stockings"),
    ("double-agent", "hugo"): ("a hand inside his jacket pocket, a smile a little too smooth", "double-breasted navy pinstripe suit, pale blue shirt with white collar, gold tie and matching pocket square, a slim black leather briefcase, a gold signet ring, polished black shoes"),
    ("double-agent", "paloma"): ("one hand on a chrome microphone stand, mid-breath before a song", "floor-length flame-red sequinned gown with a halter neckline, long matching gloves, gold hoop earrings, a red flower in her hair, gold heels at the hem"),
    ("double-agent", "enzo"): ("a pair of driving gloves slapped into his palm, a winner's grin", "black leather racing jacket worn open over a white roll-neck, slim cream trousers, a red silk scarf at the neck, aviator sunglasses pushed up in his hair, tan driving gloves, black leather ankle boots"),
}

# name: (person in the English app, person from Spain, region of Spain)
PEOPLE = {
    "marisol": ("a magnetic pirate captain of thirty-eight, warm brown skin, dark amber eyes, high cheekbones, long loose black curls, a thin scar through one eyebrow", "a magnetic pirate captain of thirty-eight, sun-browned olive skin, dark amber eyes, strong straight nose, long loose dark-brown waves, a thin scar through one eyebrow", "Cádiz in Andalusia"),
    "tomas": ("a broad, handsome quartermaster of forty-four, deep dark-brown skin, close-cropped black hair with some grey, trimmed beard, calm serious eyes", "a broad, handsome quartermaster of forty-four, weathered olive skin, short black hair with some grey, full trimmed beard, calm serious brown eyes", "Galicia"),
    "quill": ("a lean, clever ship's surgeon of forty-one, pale skin, sharp cheekbones, long ash-brown hair tied back, cool grey eyes, a wry mouth", "a lean, clever ship's surgeon of forty-one, light olive skin, long narrow face, long dark-brown hair tied back, hazel eyes, a wry mouth", "Salamanca in Castile"),
    "belle": ("a voluptuous, radiant tavern owner of forty-two, rosy freckled skin, sparkling green eyes, abundant red curls half pinned up", "a voluptuous, radiant tavern owner of forty-two, warm olive skin, sparkling dark eyes, abundant black curls half pinned up", "Seville"),
    "nell": ("a wiry, pretty sailmaker of twenty-nine, wind-tanned skin, bright blue eyes, a gap-toothed grin, sun-bleached dark-blonde plait", "a wiry, pretty sailmaker of twenty-nine, tanned olive skin with freckles, bright brown eyes, a gap-toothed grin, long chestnut plait", "the coast of Cantabria"),
    "jack": ("a rakish helmsman of thirty-four, bronzed skin, light brown wavy hair to the collar, short stubble, laughing blue-grey eyes, a slightly bent nose", "a rakish helmsman of thirty-four, bronzed olive skin, black wavy hair to the collar, short stubble, laughing dark eyes, a slightly bent nose", "Mallorca"),
    "alonso": ("a proud Spanish gentleman of thirty-seven, light olive skin, long oval face, pointed dark beard and moustache, wavy black hair, intense brown eyes", "a proud gentleman of thirty-seven, light olive skin, square face, short dark beard, wavy dark-brown hair, intense green-brown eyes", "Toledo in Castile"),
    "zephyrine": ("a mesmerising card reader of fifty, light brown skin, long silver-streaked black hair, hooded dark eyes lined in kohl, a knowing mouth", "a mesmerising card reader of fifty, olive skin, long silver-streaked black hair, hooded black eyes lined in kohl, a knowing mouth", "Granada in Andalusia"),
    "lola": ("a dazzling saloon singer of thirty-six, golden tan skin, large dark eyes, glossy dark-brown upswept hair with loose curls, a beauty mark, a husky smile", "a dazzling saloon singer of thirty-six, olive skin, large black eyes, glossy black upswept hair with a curl on the forehead, a beauty mark, a husky smile", "Málaga in Andalusia"),
    "wade": ("a tall, rugged sheriff of forty-six, sun-lined fair skin, clean-shaven strong jaw, short brown hair greying at the temples, steady blue eyes", "a tall, rugged sheriff of forty-six, sun-lined olive skin, clean-shaven strong jaw, short black hair greying at the temples, steady brown eyes", "Extremadura"),
    "cass": ("a cool, striking card player of thirty-three, dark brown skin, sculpted cheekbones, long black braids tied back, half-lidded brown eyes", "a cool, striking card player of thirty-three, fair olive skin, angular cheekbones, long straight dark-brown hair tied back, half-lidded green eyes", "the Basque Country"),
    "doc": ("a dissolute, elegant doctor of forty-three, pale skin, hollow cheeks, wavy dark-blond hair, trimmed goatee, tired clever eyes", "a dissolute, elegant doctor of forty-three, light olive skin, hollow cheeks, wavy black hair, trimmed goatee, tired clever dark eyes", "Madrid"),
    "josie": ("a deceptively sweet beauty of twenty-eight, porcelain skin, honey-blonde ringlets, big blue eyes, a dimple in one cheek", "a deceptively sweet beauty of twenty-eight, fair skin, chestnut ringlets, big brown eyes, a dimple in one cheek", "Valencia"),
    "stone": ("a gaunt, compelling preacher of forty-eight, weathered skin, long steel-grey hair, neat short beard, fierce pale eyes", "a gaunt, compelling preacher of forty-eight, weathered olive skin, long grey-black hair, neat short dark beard, fierce black eyes", "Aragon"),
    "kid": ("a cocky, handsome gunslinger of twenty-seven, clearly a grown man, square jaw with light stubble, tousled sandy hair, bright hazel eyes", "a cocky, handsome gunslinger of twenty-seven, clearly a grown man, square jaw with dark stubble, tousled dark-brown hair, bright dark eyes", "Almería in Andalusia"),
    "adelaide": ("a formidable, attractive newspaper editor of forty-five, light brown skin, neat dark curls pinned up with a grey streak, quick intelligent eyes", "a formidable, attractive newspaper editor of forty-five, fair olive skin, neat dark-brown hair pinned up with a grey streak, quick intelligent hazel eyes", "Barcelona in Catalonia"),
    "magnus": ("an eccentric tycoon of fifty, Scandinavian looks, long lean face, swept-back shoulder-length white-blond hair, trimmed blond beard, ice-blue eyes", "an eccentric tycoon of fifty, long lean face, swept-back shoulder-length dark hair streaked with grey, trimmed grey-black beard, bright green eyes, olive skin", "Bilbao in the Basque Country"),
    "theo": ("a guarded tech founder of thirty-seven, South Asian features, warm brown skin, thick side-swept black hair, neat short beard, attentive dark eyes", "a guarded tech founder of thirty-seven, light olive skin, thick side-swept dark-brown hair, neat short beard, attentive dark eyes, narrow face", "Barcelona in Catalonia"),
    "bruno": ("a powerful, handsome magnate of fifty-eight, tanned Mediterranean skin, thick wavy silver hair, full silver beard, dark eyes, broad shoulders", "a powerful, handsome magnate of fifty-eight, tanned olive skin, thick wavy silver hair, short silver beard, dark eyes, a strong nose, broad shoulders", "Valencia"),
    "indigo": ("a luminous pop star of thirty-one, deep brown skin, very short platinum-dyed natural curls, wide-set dark eyes, sculpted face", "a luminous pop star of thirty-one, golden olive skin, chin-length jet-black bob with a blunt fringe, wide-set dark eyes, sculpted face", "Seville"),
    "bibi": ("a glamorous beauty entrepreneur of thirty-six, East Asian features, long glossy caramel-highlighted hair, bold brows, confident pout", "a glamorous beauty entrepreneur of thirty-six, light olive skin, long glossy honey-highlighted brown hair, bold dark brows, hazel eyes, confident smile", "Marbella in Andalusia"),
    "margot": ("a lethal, elegant lawyer of forty-seven, fair skin, sleek jaw-length dark-red hair, sharp green eyes, strong jaw", "a lethal, elegant lawyer of forty-seven, fair olive skin, sleek jaw-length black hair, sharp dark eyes, strong aquiline nose", "Madrid"),
    "casimir": ("a charming prince of forty, light brown skin, long dark lashes, wavy chestnut hair, trimmed moustache, heavy-lidded brown eyes", "a charming prince of forty, light olive skin, wavy dark-blond hair, short beard, heavy-lidded brown eyes, long patrician nose", "Santander in Cantabria"),
    "juniper": ("a glowing wellness guru of forty-four, freckled skin, long wavy copper-brown hair with grey strands, soft hazel eyes, laugh lines", "a glowing wellness guru of forty-four, sun-kissed olive skin, very long wavy dark-brown hair with grey strands, soft green eyes, laugh lines", "Ibiza"),
    "contessa": ("a spellbinding Venetian hostess who looks forty-five, porcelain-pale skin, black hair piled high with a white streak, dark eyes, a cruel lovely mouth", "a spellbinding hostess who looks forty-five, very pale skin, black hair parted in the centre and piled low with a white streak, black eyes, arched nose, a cruel lovely mouth", "Castile"),
    "sebastian": ("a decadent English lord who looks thirty-four, pale skin, tousled golden-brown hair, violet-shadowed grey eyes, a perfect bored mouth", "a decadent lord who looks thirty-four, very pale skin, tousled black hair, violet-shadowed dark eyes, a perfect bored mouth", "Córdoba in Andalusia"),
    "ines": ("a fierce Castilian duellist who looks thirty-two, pale olive skin, straight black hair in a low knot, burning brown eyes, a proud nose", "a fierce duellist who looks thirty-two, pale olive skin, dark-brown hair in a thick braid over one shoulder, burning amber eyes, a proud nose", "Ávila in Castile"),
    "anselm": ("a fallen priest who looks forty, ashen dark-brown skin, shaved head, sculpted cheekbones, sorrowful luminous eyes", "a fallen priest who looks forty, ashen olive skin, cropped black hair, short beard, sculpted cheekbones, sorrowful luminous green eyes", "Burgos in Castile"),
    "viktor": ("a commanding Transylvanian count who looks fifty-two, pale skin, long iron-grey hair tied back, grey moustache, deep-set steel eyes", "a commanding count who looks fifty-two, pale olive skin, long black hair with iron-grey streaks tied back, dark moustache and small beard, deep-set black eyes", "Aragon"),
    "odette": ("a ravishing Paris soprano who looks thirty, moon-pale skin, strawberry-blonde hair in a high 1899 chignon, grey-green eyes, full lips", "a ravishing soprano who looks thirty, moon-pale skin, dark-auburn hair in a high 1899 chignon, large dark eyes, full lips", "Valencia"),
    "cosimo": ("a sensual perfumer who looks forty-three, light olive skin, dark curls to the jaw, a pointed small beard, long-lashed brown eyes, a soft plump face", "a sensual perfumer who looks forty-three, pale olive skin, wavy dark-brown hair to the jaw, a pointed small beard, long-lashed green eyes, a round handsome face", "Granada in Andalusia"),
    "isolde": ("a quietly alluring archivist who looks thirty-eight, very pale freckled skin, dark-red hair in a loose Edwardian bun, clever blue eyes", "a quietly alluring archivist who looks thirty-eight, very pale skin, black hair in a loose Edwardian bun, clever hazel eyes, a small mole on her cheek", "Asturias"),
    "constance": ("a commanding spymaster of fifty-four, fair skin, sculpted silver bob of 1965, piercing blue eyes, elegant cheekbones", "a commanding spymaster of fifty-four, fair olive skin, sculpted black 1965 bob with a silver streak, piercing dark eyes, elegant aquiline nose", "Madrid"),
    "rafe": ("a devastating field agent of thirty-eight, light brown skin, short dark curly hair, clean-shaven strong jaw, warm brown eyes, a small scar on the chin", "a devastating field agent of thirty-eight, light olive skin, short wavy dark-brown hair, clean-shaven strong jaw, green eyes, a small scar on the chin", "San Sebastián in the Basque Country"),
    "natalia": ("a former ballet star of thirty-four, pale skin, ash-blonde hair in a sleek 1965 chignon, long neck, slanting grey eyes", "a former ballet star of thirty-four, pale olive skin, black hair in a sleek 1965 chignon, long neck, slanting dark eyes", "Zaragoza in Aragon"),
    "otto": ("an endearing, attractive inventor of forty-nine, fair skin, wild greying brown hair, short beard, bright eyes behind thick glasses", "an endearing, attractive inventor of forty-nine, olive skin, wild greying black curls, short beard, bright brown eyes behind thick glasses", "Girona in Catalonia"),
    "camille": ("a quietly dazzling code clerk of twenty-nine, dark brown skin, short rounded 1965 afro, bright almond eyes, a tiny gap in her smile", "a quietly dazzling code clerk of twenty-nine, light olive skin, short dark-brown 1965 pixie cut, big bright brown eyes, a tiny gap in her smile", "Alicante"),
    "hugo": ("a polished embassy official of forty-five, pink fair skin, neat blond side parting, thin moustache, pale calculating eyes", "a polished embassy official of forty-five, light olive skin, neat dark side parting with brilliantine, thin moustache, dark calculating eyes", "Valladolid in Castile"),
    "paloma": ("a sultry casino singer of thirty-three, golden brown skin, long voluminous dark hair in 1965 waves, smoky brown eyes, a wide smile", "a sultry casino singer of thirty-three, golden olive skin, long voluminous black hair in 1965 waves, smoky black eyes, a wide smile", "Jerez in Andalusia"),
    "enzo": ("a daredevil racing driver of thirty-five, tanned skin, swept-back dark-blond hair, strong nose, stubble, laughing green eyes", "a daredevil racing driver of thirty-five, tanned olive skin, swept-back black hair, strong nose, stubble, laughing brown eyes", "Málaga in Andalusia"),
}

# Rooms without people, 4:5, for the shop page, the invitation and the link previews.
COVERS = {game: scene for game, scene in SCENES.items()}
COVER_EXTRA = {
    "sirens-share": "A captain's table laid for eight with pewter plates, rum bottles, candles, a pile of gold coins and one empty captain's chair pushed back in haste.",
    "perdition": "A round card table with eight chairs, scattered plain playing cards, whisky glasses, poker chips and one chair knocked over.",
    "butler": "A long dining table laid for eight with crystal, orchids and place settings, one chair pushed back and a silver tray lying on the floor.",
    "heartbeat": "A long supper table laid for eight with black candles, dark roses, red wine in crystal glasses and a closed velvet-lined casket on a stand.",
    "double-agent": "The roulette table with stacks of plain chips, eight champagne coupes, an open black briefcase with sealed envelopes and one chair pushed back.",
}

WOMEN = set(
    "marisol belle nell zephyrine lola cass josie adelaide indigo bibi margot juniper"
    " contessa ines odette isolde constance natalia camille paloma".split()
)


def person(name, column):
    """Says first whether it is a man or a woman: "a pirate captain" alone came out as a man."""
    return f"{'A woman' if name in WOMEN else 'A man'}: {PEOPLE[name][column]}"


NEW_EN = {k: (person(k[1], 0), None, *v) for k, v in OUTFITS.items()}
NEW_ES = {k: (person(k[1], 1), PEOPLE[k[1]][2], *v) for k, v in OUTFITS.items()}


def cover_requests():
    out = []
    for i, (game, (where, behind, film)) in enumerate(SCENES.items()):
        out.append({"index": i, "params": {
            "model": "gpt_image_2_6", "quality": "high", "resolution": "2k", "aspect_ratio": "4:5",
            "use_case": "places",
            "prompt": f"A real photograph of an empty room, taken in {where}. No people. {COVER_EXTRA[game]}"
                      f" The room: {behind}. Upper third calmer and darker than the rest. Shot on {film}."
                      " Cinematic, moody, elegant, mysterious. Real materials and wear. It must look like a genuine"
                      " photograph, not a painting, illustration or 3D render. No text, no lettering, no logos,"
                      " no border.",
        }})
    return out
