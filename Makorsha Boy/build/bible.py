STYLE = ("Stylised 3D animated feature film still, hand-painted textures with visible brush strokes, rounded expressive character design, "
 "real-world cinematic lighting, one motivated light source, soft film grain, 16:9 widescreen frame")
NEG = "No text, no letters, no logos, no watermark."

# key: (display name, exact costume/design line, reference sheet)
CH = {
"O_HOME": ("Ozil","OZIL, a small 5-year-old boy with big dark brown eyes, round cheeks and messy black hair with one tuft sticking up, wearing a faded red zip-up hoodie with a blue heart-shaped patch on the left elbow, grey pajama trousers and thick white socks","C01_ozil_home"),
"O_WET": ("Ozil","OZIL, a small 5-year-old boy with big dark brown eyes, round cheeks and wet black hair stuck to his forehead, wearing a rain-darkened faded red zip-up hoodie with a blue heart-shaped patch on the left elbow, grey pajama trousers and shiny navy blue rain boots","C01_ozil_home"),
"O_STEP": ("Ozil","OZIL, a small 5-year-old boy with big dark brown eyes, round cheeks and messy black hair with one tuft sticking up, wearing a faded red zip-up hoodie with a blue heart-shaped patch on the left elbow, grey pajama trousers and navy blue rain boots","C01_ozil_home"),
"O_HERO": ("Ozil (masked)","OZIL AS MAKORSHA BOY, a small 5-year-old boy, hood up, whole face covered by a homemade red-and-white checked cotton cloth mask with two round eye holes knotted at the back, big dark brown eyes visible through the holes, faded red zip-up hoodie with a blue heart-shaped patch on the left elbow, grey pajama trousers, navy blue rain boots","C02_ozil_hero"),
"O_SCHOOL": ("Ozil","OZIL, a small 5-year-old boy with big dark brown eyes, round cheeks and messy black hair with one tuft sticking up, wearing a faded red zip-up hoodie with a blue heart-shaped patch on the left elbow and dark blue jeans","C01_ozil_home"),
"F": ("Fahim","@FAHIM as designed in his character sheet, very tall and broad at 6 foot 2, wearing an open camel-brown winter parka over a navy blue button-up shirt, charcoal trousers and navy sneakers","C03_fahim"),
"F_CAST": ("Fahim","@FAHIM as designed in his character sheet, very tall and broad at 6 foot 2, wearing an open camel-brown winter parka over a navy blue button-up shirt, charcoal trousers and navy sneakers, his LEFT forearm in a plain white plaster cast held in a pale blue sling","C04_fahim_cast"),
"F_HOME": ("Fahim","@FAHIM as designed in his character sheet, very tall and broad at 6 foot 2, wearing an untucked navy blue button-up shirt, charcoal trousers and thick socks, his LEFT forearm in a plain white plaster cast held in a pale blue sling","C04_fahim_cast"),
"S": ("Suraya","SURAYA, a slim woman in her mid-twenties with large round glasses and one long black braid, wearing a teal wool cardigan over a cream salwar kameez and soft grey house slippers","C05_suraya"),
"S_WET": ("Suraya","SURAYA, a slim woman in her mid-twenties with large round glasses blurred white by rain and frost and one long wet black braid, wearing a rain-darkened teal wool cardigan over a cream salwar kameez and soaked grey house slippers","C05_suraya"),
"SF": ("Safura","SAFURA, a tiny 2-and-a-half-year-old toddler girl with big dark brown eyes, round cheeks and two short black pigtails sticking straight up, wearing a puffy soft lavender fleece sleepsuit with feet","C16_safura"),
"N": ("Nana","NANA, a thin gentle man in his seventies with a short white beard and a grey knitted cap, wearing a brown wool shawl over a cream sweater, a green checked lungi and thick grey socks","C06_nana"),
"B": ("Baba","BABA, a sturdy man in his late thirties with a thick moustache and kind tired eyes, wearing a dark green padded jacket and a white cook's apron","C07_baba"),
"P": ("Mr. Pruitt","MR. PRUITT, a slim man of about sixty with neat silver hair, pale skin and a permanent pleasant smile, wearing a spotless beige overcoat, a pale grey scarf and black leather gloves","C08_pruitt"),
"T": ("Teddy","TEDDY, a tired man in his early thirties with light skin, sandy stubble and hollow eyes, wearing a worn brown canvas work jacket and a big bright yellow knitted hat with a large yellow pom-pom","C09_teddy"),
"J": ("June","JUNE, a small 5-year-old girl with light skin and curly sandy-brown hair, wearing a lilac winter coat and a small bright yellow knitted hat with a yellow pom-pom","C10_june"),
"C": ("Mrs. Chen","MRS. CHEN, a short sharp-eyed Chinese-American woman of about sixty with a grey bob haircut, wearing a white pharmacist's coat over a dark purple sweater","C11_chen"),
"BP": ("Mr. Baptiste","MR. BAPTISTE, a tall upright elderly Haitian-American man with dark brown skin and a white moustache, wearing a long charcoal overcoat and a black wool cap","C12_baptiste"),
"I": ("Inspector","THE CITY INSPECTOR, a calm middle-aged Black woman with short natural hair, wearing a navy blue work jacket and holding a plain clipboard","C13_inspector"),
"AAT": ("Aat","AAT, a tiny round silver spider the size of a fingernail with eight short legs, two big shiny black eyes and a faint blue-white glow","C14_aat"),
}

# key: (title, plate description with fixed anchors, light)
LOC = {
"L01": ("Hill street, night","a steep residential street of narrow brick and vinyl-sided houses in Jamaica, Queens, running downhill to the glowing shops of a wide avenue; anchors: two tall black lamp posts facing each other across the street halfway down, a leaning bare tree, a narrow three-storey house with a green front door and four stone steps","deep blue winter night, warm sodium lamp pools, faint moon"),
"L02": ("Living room, facing the front door","a small crowded living room in an old rented house, seen toward the front; anchors: a green front door on the left, a tall frosted bay window with a wooden armchair on the right, a cast-iron radiator under the window, a low lamp on a stool, peeling pale blue walls","cold blue window light with one small warm lamp"),
"L03": ("Living room, facing the kitchen","the same small living room seen the other way; anchors: an open kitchen doorway on the right glowing deep amber with drifting steam and no one visible inside, a brown sofa, a wall of coats on hooks, peeling pale blue walls","cold blue room, strong amber light spilling from the kitchen doorway"),
"L04": ("Living room, overhead","the same living room seen from directly above: worn floorboards, a cast-iron radiator along one edge, bare floor space in the middle","cold blue light with a warm amber edge from one side"),
"L05": ("Living room ceiling","the cracked white plaster ceiling of the same living room with a small brass light fitting and a brown damp stain","soft cold light from the window side"),
"L06": ("Bedroom","a tiny bedroom shared by two small children: one narrow bed and one wooden toddler cot, a pale cream wall, a small window with a streetlight outside, a round wall clock","blue night with a stripe of orange streetlight"),
"L07": ("Rooftop","a flat tar rooftop of a Queens house: anchors: a brown brick chimney, a wooden water-stained hatch, a puddle, rooftops and a distant elevated railway behind","bright pale winter noon, crisp shadows"),
"L08": ("Classroom","a kindergarten classroom with very small tables and chairs, paper snowflakes in the window, a tiny low wooden door","soft bounced winter daylight"),
"L09": ("Front steps","four stone steps with a black iron railing leading up to the green front door of the narrow rented house, the steep street beside it","blue dusk with one warm porch lamp above the door"),
"L09R": ("Front steps, reverse","looking out from the front steps across the steep street to the houses opposite: black iron railing in the near foreground, a tall black lamp post, brick houses with a few lit windows","blue dusk, warm porch light falling from behind camera"),
"L14R": ("Front steps ice night, reverse","looking out from the icy front steps across the steep street to the dark houses opposite: ice-coated black iron railing in the near foreground, a tall black lamp post, a leaning bare tree cased in ice","blue night, freezing rain, warm porch light falling from behind camera"),
"L15R": ("Front steps morning, reverse","looking down from the icy front steps to the street and the houses opposite: glittering black iron railing in the near foreground, a tall black lamp post, brick houses","low golden winter sunrise from the right, long blue shadows"),
"L10R": ("Hillside Avenue, reverse","the opposite side of the same avenue: dark parked cars, a bus shelter, blurred blue and green shop light through rain","night, coloured light on wet ground, rain"),
"L10": ("Hillside Avenue","a busy avenue of small South Asian sweet shops, grocers and a pharmacy with glowing awnings in blurred coloured light, wet pavement; anchor: a silver food cart with a striped green-and-white umbrella at the corner","night, coloured shop light reflected on wet ground"),
"L18": ("Hillside Avenue, day","the same avenue of small South Asian sweet shops, grocers and a pharmacy with blurred awnings; anchor: the silver food cart with the striped green-and-white umbrella at the corner","clear cold winter sunlight, melting ice dripping"),
"L11": ("Under the railway bridge","a dark street beneath a heavy steel railway viaduct, dripping girders, one buzzing white light on a pillar","near darkness, one cold white light, rain curtains at both ends"),
"L12": ("Hallway","a narrow hallway with a long mirror, a row of shoes, a small metal bin, the inside of the green front door with a round brass doorknob","dim blue, amber glow from the kitchen end"),
"L13": ("Hill street, ice storm","the same steep street in an ice storm, every branch, wire and railing coated in clear glass-like ice; anchors: two tall black lamp posts facing each other across the street halfway down, a leaning bare tree, the narrow house with the green door on the left, the silver food cart with the green-and-white umbrella at the bottom corner on the right","power out: deep blue moonlit night, only a cold moon and the cart's warm lantern"),
"L14": ("Front steps, ice night","the four stone steps with black iron railing and the green front door, everything coated in clear ice, freezing rain falling","blue night, one warm porch lamp, ice sparkling"),
"L15": ("Front steps, morning","the four stone steps with black iron railing and the green front door, everything coated in glittering ice","low golden winter sunrise, long shadows, blue shade"),
"L16": ("Living room, warm","the same small living room, now warm: the cast-iron radiator steaming gently, window glass clear, low lamp on the stool, brown sofa pushed back","the whole room filled with deep amber light, moonlight at the window"),
"L17": ("Taxi interior","the inside of a yellow taxi: worn black seats, a string of wooden beads on the mirror, fogged windows","dim, light only from outside the glass"),
}
PROPS = {
"P01_cab":"an unbranded bright yellow sedan taxi with a plain white roof lamp and a small dent in the rear left door",
"P02_mask":"a homemade mask of red-and-white checked cotton gamcha cloth with two round eye holes",
"P03_tiffin":"a three-tier round stainless steel tiffin box with a wire handle and one small dent",
"P04_matchbox":"a small plain wooden matchbox tray lined with a scrap of red-and-white checked cloth",
"P05_web":"a single thick glowing white thread, smooth as wet silk, about as thick as a finger",
"P06_envelope":"a plain cream paper envelope, blank, slightly crumpled",
"P07_notebook":"a small teal notebook with a plain glass thermometer clipped to it",
"P08_marks":"one thick black charcoal line low on a pale cream wall, with short red crayon strokes beside it",
"P09_cart":"a silver street food cart with a striped green-and-white umbrella, a warm lantern and one red ketchup bottle",
}
