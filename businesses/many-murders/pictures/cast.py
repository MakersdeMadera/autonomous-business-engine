"""Picture briefs for the Many Murders cast.

python3 cast.py <spanish|new-en|new-es|covers> [name ...] > requests.json   (at most 12 per batch)
The JSON is what Higgsfield's generate_image_batch takes.
"""
import json
import sys

import new_games

END = (
    " Shot like a glamorous fashion editorial of the period: cinematic light, confident, charismatic, alluring"
    " and stylish, a person anyone would love to become for one night. Fully clothed and tasteful. Real skin with"
    " natural texture, real creases in the fabric, ordinary human proportions, natural hands. An invented person"
    " who resembles no celebrity. It must look like a genuine photograph, not a painting, illustration or 3D"
    " render. No text, no border."
)

# Scene of each game: (when and where, what is behind, film)
SCENES = {
    "blackwood": (
        "March 1936 in the hall of an English country house",
        "a plum-walled hall with oak panelling, a patterned rug and one warm lamp",
        "a large-format plate camera at eye level, lamplight and one soft flash, authentic early colour process"
        " with slightly faded natural colour, fine film grain",
    ),
    "omerta": (
        "autumn 1957 in the back room of an Italian-American restaurant in New York",
        "dark walnut panelling, a dining table with a white cloth, a red leather banquette and a tiled floor",
        "1957 colour slide film with a medium-format press camera at eye level, warm wall lamps and one soft"
        " flash, rich period colour, fine film grain",
    ),
    "midnight-count": (
        "1962 in the VIP lounge of a Las Vegas casino",
        "teal velvet drapes, a brass lamp and a patterned carpet",
        "1962 colour slide film with a medium-format press camera at eye level, warm lounge lamps and one soft"
        " flash, rich period colour, fine film grain",
    ),
}

# The Spanish-language cast: people from Spain, in the costumes of the English pictures.
SPAIN = (
    " This person is European Spanish, born and raised in Spain, with the features typical of {region};"
    " not Latin American."
)

# game, name: (person, region of Spain, pose, outfit)
SPANISH = {
    ("blackwood", "vivienne"): ("a strikingly beautiful widow of forty-six, magnetic and unreadable, long oval face, fine aquiline nose, large dark eyes, fair olive skin, black hair in a sculpted low 1930s wave with one silver streak", "Castile", "one hand on her hip, chin lifted, one eyebrow slightly raised", "figure-skimming floor-length black velvet 1930s evening gown with long sleeves and a small train, sheer black lace shawl slipping off one shoulder, long strand of pearls, antique brooch, deep red lipstick, black satin heels just visible"),
    ("blackwood", "james"): ("a dashing army captain of thirty-nine, square face, thick black eyebrows, warm brown eyes, light olive skin, dark slicked-back hair, trim moustache, a gambler's faint smile", "Andalusia", "relaxed, one hand straightening his cuff", "black 1930s dinner suit, white dress shirt, black bow tie, a small plain ribbon bar on the chest, white pocket handkerchief, polished black patent shoes"),
    ("blackwood", "helena"): ("a brilliant and very attractive physician of thirty-seven, cool knowing half-smile, heart-shaped face, straight nose, hazel eyes, fair skin with a few freckles, dark chestnut hair in soft waves loosely pinned", "the Basque Country", "weight on one hip, looking straight through the viewer", "sharply cut, waist-fitted dark plaid tweed suit with a slim mid-calf skirt, ivory silk blouse with a loose bow, elegant round spectacles held in one gloved hand, seamed stockings, burgundy heeled oxfords, small leather doctor's bag"),
    ("blackwood", "isabella"): ("a jazz singer of thirty-one, stage-bright and watchful, high cheekbones, big black almond eyes, strong dark brows, golden olive skin, glossy black hair in sculpted 1930s waves", "Seville", "one hand resting at her throat as if about to sing", "floor-length glittering bronze beaded evening gown, long dark satin gloves, jewelled headpiece, drop earrings, gold evening shoes at the hem"),
    ("blackwood", "crane"): ("a devastatingly elegant solicitor of fifty-four, lean, long face, prominent straight nose, thick silver hair swept back, black brows, dark eyes, light olive skin, a dangerous calm", "Old Castile", "one hand in his pocket, the faintest smile", "perfectly tailored charcoal three-piece suit nipped at the waist, burgundy silk tie, gold pocket watch chain, fine wire spectacles, black Oxford shoes, a locked oxblood leather briefcase in one hand"),
    ("blackwood", "agatha"): ("a housekeeper of fifty with severe, commanding beauty, sculpted cheekbones, strong nose, near-black eyes, dark hair with silver at the temples in a perfect low chignon with a centre parting, a look that says she knows everything", "Aragon", "upright, slowly turning a key in her fingers, a secretive half-smile", "immaculate fitted long black 1930s dress with a crisp white collar and cuffs, a ring of old iron keys hanging from a slim belt, dark lipstick, black stockings, polished black heeled lace-up shoes"),
    ("blackwood", "finch"): ("an unexpectedly handsome priest of thirty-eight, tousled dark-brown hair, short dark stubble, tormented green eyes, hollow cheeks, light olive skin", "Galicia", "leaning one shoulder on the panelling, brooding, a man with a secret", "well-fitted black clerical shirt with white collar, slim long dark overcoat worn open, black trousers, black leather boots, a small worn prayer book in one hand"),
    ("blackwood", "poppy"): ("a dazzling socialite of twenty-nine, mischievous sideways smile, round face with dimples, bright brown eyes with smoky make-up, fair olive skin, glossy dark-brown bob with a kiss curl", "Madrid", "mid-step as if caught dancing", "shimmering champagne-gold beaded and fringed knee-length dress swinging as she moves, long bead necklace, long black gloves, sheer stockings, gold T-strap dance shoes, a slim cigarette holder without a cigarette in one hand and a champagne coupe in the other"),
    ("omerta", "rocco"): ("a powerfully built, ruggedly handsome man of thirty-four, wide jaw, thick neck, broken-looking nose, dark smouldering eyes, heavy black brows, olive skin, short black hair with one loose curl", "Navarre", "jacket hooked open by a hand in his pocket, staring down the viewer", "beautifully cut black suit over broad shoulders, white shirt open at the collar, thin gold chain, gold signet ring, black leather shoes, a toothpick in the corner of his mouth"),
    ("omerta", "lucia"): ("a stunning, icy woman of thirty-five, angular face, sharp cheekbones, pale olive skin, grey-green eyes, black set waves over one eye, arched brow", "Castile", "one hand on her hip, unimpressed and in charge", "sharply tailored black wiggle dress of 1957 to mid-calf with a nipped waist and a wide elegant collar, small gold crucifix, red lipstick, short black gloves, small black handbag, seamed stockings, black stilettos"),
    ("omerta", "silvio"): ("a dangerously charming man of thirty-nine, long face, slightly hooked nose, sleepy dark eyes, a crooked seductive smile, clean-shaven, tanned olive skin, glossy black hair combed back with a slight wave", "Málaga in Andalusia", "adjusting a cufflink, about to wink", "immaculate midnight-blue silk-sheen suit, burgundy silk tie loosened a touch and matching pocket square, gold cufflinks, highly polished black shoes"),
    ("omerta", "carmela"): ("a nightclub singer of thirty, warm yet careful, soft oval face, full lips, big dark-brown eyes, golden olive skin, long dark-chestnut waves with a white gardenia", "Córdoba in Andalusia", "one gloved hand lightly on the back of a chair, looking over her shoulder", "deep red satin full-skirted 1950s cocktail dress, long black gloves, sheer stockings, black heels"),
    ("omerta", "nunzio"): ("a magnificent silver fox of fifty-nine, weathered olive skin, deep-set piercing dark eyes, long straight nose, thick white hair swept back, trimmed silver beard, quiet power", "Extremadura", "still, calculating, the most dangerous person in the room", "impeccable dove-grey three-piece suit, dark red silk tie, long charcoal overcoat draped over his shoulders, gold-rimmed reading glasses on a chain, black shoes, a worn leather notebook in one hand"),
    ("omerta", "pina"): ("a gorgeous, earthy, full-figured woman of forty-seven, laughing dark eyes, rosy cheeks, light olive skin, thick dark-brown curls tumbling from a loose bun, gold hoop earrings, red lipstick", "Valencia", "one hand on her hip, teasing, daring the viewer to refuse a second plate", "fitted dark floral 1957 dress with a full mid-calf skirt, sleeves pushed up, a white apron tied tightly at the waist, black heels, a wooden spoon held like a weapon"),
    ("omerta", "franca"): ("a composed, faintly amused heiress of thirty-three, fine-boned face, small beauty mark, light brown eyes, fair skin, short dark-brown 1950s hair swept to one side", "Barcelona in Catalonia", "arms loosely crossed, chin tilted, waiting for someone to make a mistake", "fitted black velvet mid-calf cocktail dress, very dark lipstick, one dramatic emerald necklace, black stiletto heels"),
    ("omerta", "joey"): ("a boyishly handsome, wiry man of thirty, mischievous grin, narrow face, dark-brown curls, bright brown eyes, light olive skin", "Cádiz in Andalusia", "tossing a set of car keys, caught mid-laugh", "loose 1957 caramel-brown suit worn with street style, cream shirt open at the neck, patterned tie undone, brown fedora tipped back, two-tone brown and white shoes"),
    ("midnight-count", "frankie"): ("an irresistible crooner of forty-three, tousled dark-brown hair greying at the sides, tired bedroom-brown eyes, square stubbled jaw, light olive skin, crooked smile", "Alicante", "leaning back slightly with one hand in his pocket, as if about to sing", "black tuxedo with satin lapels, white dress shirt open at the neck, black bow tie hanging undone, black patent shoes, a whisky glass of mostly ice in one hand"),
    ("midnight-count", "ruby"): ("a revue dancer of thirty-one, poised and armoured, long neck, strong brows, wide-set dark eyes with 1962 winged eyeliner, golden olive skin, deep dark-auburn hair in a tall 1962 updo", "Granada in Andalusia", "a dancer's posture, one hand on her hip showing the ring", "floor-length coral sequinned evening gown, white feather boa over the shoulders, a very visible diamond ring, silver heels at the hem"),
    ("midnight-count", "cy"): ("a darkly magnetic casino owner of fifty, tall, broad forehead, strong Roman nose, heavy-lidded black eyes, olive skin, black hair silvering at the temples, thin moustache", "Asturias", "standing as if he owns the building, amused and dangerous", "razor-sharp black sharkskin suit, white shirt, narrow black tie with a gold tie bar, white pocket handkerchief, pinky ring, polished black shoes, an unlit cigar in one hand"),
    ("midnight-count", "vernon"): ("a sleek, handsome pit boss of forty-seven, chiselled narrow face, side-parted dark hair with grey at the temples, dark brown eyes, slim steel glasses, pale olive skin, poker face", "Burgos in Castile", "fanning a deck of cards in one hand, eyes locked on the viewer", "immaculate slim black 1962 suit with a fitted waistcoat, white shirt, narrow black tie, polished black shoes"),
    ("midnight-count", "dee"): ("a captivating cocktail waitress of twenty-eight, clever green eyes, knowing smile, light olive skin with a few freckles, dark honey-brown 1962 flipped hair with a pencil tucked in it", "Cantabria", "weight on one hip, as if she has just heard your secret", "crisp white fitted blouse, high-waisted slim black knee-length skirt, small black satin apron, sheer stockings, black stiletto heels, a round brass tray balanced on one hand"),
    ("midnight-count", "evelyn"): ("a glamorous rich widow of forty-six, long face, strong nose, laugh lines, dimpled wicked grin, sun-tanned olive skin, dyed dark-blonde hair with brown roots in a tall sculpted 1962 updo, dark eyebrows", "Marbella in Andalusia", "one hand lowering the sunglasses, flirtatious and fearless", "fitted floor-length turquoise satin column gown with a high bateau neckline, white fur stole trailing from one elbow, big diamond earrings and stacked diamond bracelets, dark cat-eye sunglasses lowered on her nose, silver heels at the hem"),
    ("midnight-count", "eddie"): ("a roguishly attractive comedian of thirty-six, thick curly dark-brown hair, clever hazel eyes, big expressive nose, dimples, lopsided grin, light olive skin", "Zaragoza in Aragon", "mid-shrug with one hand open as if delivering the punchline", "sharp mustard-gold dinner jacket, black bow tie undone on one side, white dress shirt, blank cue cards in the breast pocket, slim black trousers, black shoes"),
    ("midnight-count", "bunny"): ("a headline singer of forty, a star, friendly and giving nothing away, broad cheekbones, dark flashing eyes, full brows, warm olive skin, beauty mark, glossy black 1960s bouffant", "Jerez in Andalusia", "one gloved hand on her hip, the other open to an adoring audience", "floor-length emerald green sequinned gown, long matching green gloves, crystal drop earrings, green satin shoes at the hem"),
}

SCENES.update(new_games.SCENES)


def prompt(game, person, region, pose, outfit):
    where, behind, film = SCENES[game]
    return (
        f"A real full-length photograph taken in {where}. {person[0].upper()}{person[1:]}."
        + (SPAIN.format(region=region) if region else "")
        + f" Pose: {pose}. The entire body is visible from the top of the hair to the shoes, with floor below the"
        " feet and a little space above the head."
        f" Outfit clearly shown: {outfit}. Behind: {behind}. Shot on {film}." + END
    )


def requests(cast, names):
    rows = [(k, v) for k, v in cast.items() if not names or k[1] in names]
    return [
        {"index": i, "params": {"model": "gpt_image_2_6", "quality": "high", "resolution": "2k",
                                "aspect_ratio": "2:3", "use_case": "portrait_fashion",
                                "prompt": prompt(k[0], *v)}}
        for i, (k, v) in enumerate(rows)
    ]


CASTS = {"spanish": SPANISH, "new-en": new_games.NEW_EN, "new-es": new_games.NEW_ES}

if __name__ == "__main__":
    chosen = new_games.cover_requests() if sys.argv[1] == "covers" else requests(CASTS[sys.argv[1]], sys.argv[2:])
    print(json.dumps({"requests": chosen}, ensure_ascii=False, indent=1))
