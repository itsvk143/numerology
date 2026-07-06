# Detailed Numerology Traits and Descriptions Database

# Character mappings for Pythagorean and Chaldean systems
PYTHAGOREAN_MAP = {
    'A': 1, 'J': 1, 'S': 1,
    'B': 2, 'K': 2, 'T': 2,
    'C': 3, 'L': 3, 'U': 3,
    'D': 4, 'M': 4, 'V': 4,
    'E': 5, 'N': 5, 'W': 5,
    'F': 6, 'O': 6, 'X': 6,
    'G': 7, 'P': 7, 'Y': 7,
    'H': 8, 'Q': 8, 'Z': 8,
    'I': 9, 'R': 9
}

CHALDEAN_MAP = {
    'A': 1, 'I': 1, 'J': 1, 'Q': 1, 'Y': 1,
    'B': 2, 'K': 2, 'R': 2,
    'C': 3, 'G': 3, 'L': 3, 'S': 3,
    'D': 4, 'M': 4, 'T': 4,
    'E': 5, 'H': 5, 'N': 5, 'X': 5,
    'U': 6, 'V': 6, 'W': 6,
    'O': 7, 'Z': 7,
    'F': 8, 'P': 8
}

VOWELS = set('AEIOU')

NUMBER_KEYWORDS = {
    1: ["Leader", "Independent", "Ambitious", "Pioneer", "Self-Reliant"],
    2: ["Diplomat", "Peacemaker", "Sensitive", "Cooperative", "Harmonious"],
    3: ["Expressive", "Creative", "Social", "Optimistic", "Communicative"],
    4: ["Builder", "Practical", "Disciplined", "Organized", "Methodical"],
    5: ["Explorer", "Adventurous", "Versatile", "Adaptable", "Freedom-Loving"],
    6: ["Nurturer", "Responsible", "Loving", "Teacher", "Harmonizer"],
    7: ["Seeker", "Analytical", "Intuitive", "Spiritual", "Intellectual"],
    8: ["Achiever", "Executive", "Efficient", "Goal-Oriented", "Authoritative"],
    9: ["Humanitarian", "Compassionate", "Generous", "Creative", "Philanthropic"],
    11: ["Intuitive Messenger", "Inspirer", "Visionary", "Highly Sensitive", "Illuminator"],
    22: ["Master Builder", "Practical VisionaryStatus-Shaper", "Organized Achiever", "Grounded Maker"],
    33: ["Master Teacher", "Spiritual Guide", "Altruistic Protector", "Compassionate Leader"]
}

DESCRIPTIONS = {
    "life_path": {
        1: """<p><strong>Core Vibration:</strong> The pioneer, initiator, and independent leader. You are driven to forge new paths, establish your individuality, and stand alone in your convictions.</p>
<p><strong>Key Strengths:</strong></p>
<ul>
  <li>Strong ambition, courage, and original thinking.</li>
  <li>Natural ability to lead, command, and organize.</li>
</ul>
<p><strong>Challenges & Growth:</strong> Guard against ego, selfishness, and intolerance of others' paces. Your lesson is to establish true self-confidence rather than relying on external validation.</p>""",
        2: """<p><strong>Core Vibration:</strong> The diplomat, mediator, and cooperative partner. Your journey is centered around harmony, balance, and learning the power of receptivity.</p>
<p><strong>Key Strengths:</strong></p>
<ul>
  <li>Excellent listening skills, empathy, and intuitive understanding.</li>
  <li>Diplomatic nature, making you an outstanding peacemaker.</li>
</ul>
<p><strong>Challenges & Growth:</strong> Prone to over-sensitivity, codependency, and a fear of conflict. Learn to establish clear boundaries so you do not lose your sense of self in relationships.</p>""",
        3: """<p><strong>Core Vibration:</strong> The creative communicator, artist, and social uplifter. You bring joy, optimism, and self-expression into the physical world.</p>
<p><strong>Key Strengths:</strong></p>
<ul>
  <li>Charismatic speech, artistic talents, and infectiously optimistic energy.</li>
  <li>Highly imaginative and excellent in writing, acting, or speaking.</li>
</ul>
<p><strong>Challenges & Growth:</strong> Scattered energies, superficiality, and moodiness. Focus on grounding yourself and completing projects rather than starting too many at once.</p>""",
        4: """<p><strong>Core Vibration:</strong> The builder, systematic organizer, and disciplined worker. You represent stable foundations, order, and practical reality.</p>
<p><strong>Key Strengths:</strong></p>
<ul>
  <li>Highly reliable, structured, methodical, and patient.</li>
  <li>Outstanding executive ability to create long-lasting systems.</li>
</ul>
<p><strong>Challenges & Growth:</strong> Rigidity, stubbornness, and resistance to change. Your lesson is to learn flexibility and avoid getting lost in microscopic details.</p>""",
        5: """<p><strong>Core Vibration:</strong> The freedom-seeker, adventurer, and dynamic agent of change. You are here to learn and experience life through variety and versatility.</p>
<p><strong>Key Strengths:</strong></p>
<ul>
  <li>Quick intellect, highly adaptable, magnetic presence, and open-minded.</li>
  <li>Excellent communication skills and love for travel and adventure.</li>
</ul>
<p><strong>Challenges & Growth:</strong> Restlessness, impulsiveness, and fear of commitment. Cultivate focus and moderation to avoid wasting your multi-talented energy.</p>""",
        6: """<p><strong>Core Vibration:</strong> The nurturer, loving protector, and responsible counselor. Your path is centered around service, family, and home harmony.</p>
<p><strong>Key Strengths:</strong></p>
<ul>
  <li>Highly compassionate, responsible, artistic, and natural healers.</li>
  <li>Devoted to creating beautiful, harmonious environments.</li>
</ul>
<p><strong>Challenges & Growth:</strong> Codependency, martyr complexes, and being overly critical. Avoid taking on the burdens of others to the point of neglecting your own health.</p>""",
        7: """<p><strong>Core Vibration:</strong> The truth-seeker, analytical researcher, and quiet mystic. You are designed to look behind the veil and analyze the deeper mechanics of life.</p>
<p><strong>Key Strengths:</strong></p>
<ul>
  <li>Powerful analytical mind, strong intuition, and logical clarity.</li>
  <li>Natural investigator, drawn to scientific or spiritual mysteries.</li>
</ul>
<p><strong>Challenges & Growth:</strong> Isolation, cynicism, and coldness. Your lesson is to balance your need for solitude with warm social connection, sharing your inner wisdom.</p>""",
        8: """<p><strong>Core Vibration:</strong> The executive achiever, material manager, and authority figure. You navigate power, business, and financial systems.</p>
<p><strong>Key Strengths:</strong></p>
<ul>
  <li>Strong business acumen, executive vision, and practical determination.</li>
  <li>Ability to direct large organizations and manifest material wealth.</li>
</ul>
<p><strong>Challenges & Growth:</strong> Greed, misuse of authority, and workaholism. Your spiritual lesson is to balance material success with ethical principles, using wealth to help others.</p>""",
        9: """<p><strong>Core Vibration:</strong> The humanitarian, global teacher, and creative altruist. You carry the wisdom of all numbers and serve the collective good.</p>
<p><strong>Key Strengths:</strong></p>
<ul>
  <li>Deep compassion, tolerance, artistic talents, and broad-mindedness.</li>
  <li>Natural ability to inspire others and lead philanthropic efforts.</li>
</ul>
<p><strong>Challenges & Growth:</strong> Possessiveness, emotional attachment, and martyr tendencies. Learn to let go of past disappointments, serving humanity unconditionally.</p>""",
        11: """<p><strong>Core Vibration:</strong> The intuitive messenger, visionary, and spiritual inspirer. A Master Number carrying intense electric energy and spiritual insights.</p>
<p><strong>Key Strengths:</strong></p>
<ul>
  <li>Highly active gut feelings, psychic sensitivity, and charismatic influence.</li>
  <li>Acts as a bridge between high-dimensional insights and practical reality.</li>
</ul>
<p><strong>Challenges & Growth:</strong> High nervous tension, anxiety, and self-doubt. You must learn grounding techniques and develop a thick skin to navigate your sensitivity.</p>""",
        22: """<p><strong>Core Vibration:</strong> The Master Builder. Combining the spiritual vision of the 11 with the practical, hard-working execution of the 4.</p>
<p><strong>Key Strengths:</strong></p>
<ul>
  <li>Ability to materialize grand, large-scale concepts for the public good.</li>
  <li>Practical foresight, massive organizing skills, and realistic execution.</li>
</ul>
<p><strong>Challenges & Growth:</strong> Fear of failure and self-imposed pressure. Your path requires discipline, patience, and aligning your material goals with human progress.</p>""",
        33: """<p><strong>Core Vibration:</strong> The Master Teacher and protector. Embodying absolute compassion, unconditional love, and spiritual guidance.</p>
<p><strong>Key Strengths:</strong></p>
<ul>
  <li>Highly selfless, artistic, protective, and comforting presence.</li>
  <li>Guided by a profound sense of responsibility for the suffering of others.</li>
</ul>
<p><strong>Challenges & Growth:</strong> Burning out and emotional exhaustion. Your lesson is to help others without taking on their karmic burdens or neglecting your own self-healing.</p>"""
    },
    "destiny": {
        1: """<p><strong>Core Vibration:</strong> To lead, invent, and pioneer. Your life purpose is to stand on your own feet, command projects, and implement your unique ideas.</p>
<p><strong>Key Strengths:</strong> Self-reliance, initiative, and determination. You thrive when given complete authority over your goals.</p>
<p><strong>Growth Tip:</strong> Learn to listen to input from others, cultivating true confidence rather than defensive pride.</p>""",
        2: """<p><strong>Core Vibration:</strong> To act as a bridge builder, diplomat, and supportive partner. Your path lies in resolving conflicts and organizing behind the scenes.</p>
<p><strong>Key Strengths:</strong> Cooperation, patience, and attention to detail. You achieve results through teamwork and diplomacy.</p>
<p><strong>Growth Tip:</strong> Stand up for your beliefs when necessary, rather than agreeing to maintain artificial peace.</p>""",
        3: """<p><strong>Core Vibration:</strong> To inspire, entertain, and uplift. Your destiny lies in creative expression—writing, speaking, art, or performing.</p>
<p><strong>Key Strengths:</strong> Creative imagination, social charisma, and high communicative power.</p>
<p><strong>Growth Tip:</strong> Avoid scattering your focus. Commit to mastering a single creative field rather than staying superficial.</p>""",
        4: """<p><strong>Core Vibration:</strong> To bring order, structure, and reliability to the physical world. You are built to manage, construct, and implement systems.</p>
<p><strong>Key Strengths:</strong> Methodical focus, practical execution, honesty, and discipline.</p>
<p><strong>Growth Tip:</strong> Guard against rigidity. Stay open to new methods and avoid forcing others to follow your systems.</p>""",
        5: """<p><strong>Core Vibration:</strong> To experience freedom, travel, and act as a catalyst for change. You are built for communication and public relations.</p>
<p><strong>Key Strengths:</strong> High adaptability, quick learning capacity, and magnetic social energy.</p>
<p><strong>Growth Tip:</strong> Focus on self-discipline. Avoid over-indulgence in sensory pleasures and commit to long-term goals.</p>""",
        6: """<p><strong>Core Vibration:</strong> To serve, heal, and bring beauty and harmony. You are destined to act as the pillar of your home and community.</p>
<p><strong>Key Strengths:</strong> Compassion, artistic sense, reliability, and nurturing traits.</p>
<p><strong>Growth Tip:</strong> Learn to say 'no' to others' excessive demands. You cannot pour from an empty cup.</p>""",
        7: """<p><strong>Core Vibration:</strong> To analyze, seek knowledge, and uncover hidden truths. You excel in research, scientific work, philosophy, or writing.</p>
<p><strong>Key Strengths:</strong> Intuitive clarity, deep thinking, and meticulous attention to analytical processes.</p>
<p><strong>Growth Tip:</strong> Guard against isolation and intellectual arrogance. Share your deep insights warmly with the world.</p>""",
        8: """<p><strong>Core Vibration:</strong> To manage material affairs, achieve financial abundance, and direct businesses or organizations with ethical power.</p>
<p><strong>Key Strengths:</strong> Organization, authority, practical foresight, and goal orientation.</p>
<p><strong>Growth Tip:</strong> Avoid using power to control others. True success lies in lifting others up with your resources.</p>""",
        9: """<p><strong>Core Vibration:</strong> To offer selfless service, teach, and express universal love. You are built for humanitarian or artistic endeavors.</p>
<p><strong>Key Strengths:</strong> Generosity, creative vision, tolerance, and worldliness.</p>
<p><strong>Growth Tip:</strong> Release past attachments and learn to let go of expectations of personal reward for your service.</p>""",
        11: """<p><strong>Core Vibration:</strong> To act as an intuitive beacon and inspire others. Your purpose is to bring high-level awareness into practical fields.</p>
<p><strong>Key Strengths:</strong> Visionary ideas, spiritual sensitivity, and inspiring speech or writing.</p>
<p><strong>Growth Tip:</strong> Learn to manage intense emotional sensitivity and ground yourself regularly through physical activity.</p>""",
        22: """<p><strong>Core Vibration:</strong> To transform grand dreams into structural reality on a global scale. You are the ultimate master organizer.</p>
<p><strong>Key Strengths:</strong> Giant foresight, practical discipline, and large-scale management skills.</p>
<p><strong>Growth Tip:</strong> Work patiently with details. Overcome the fear of failure to execute your visionary concepts.</p>""",
        33: """<p><strong>Core Vibration:</strong> To embody compassionate leadership and guide others toward higher consciousness through unconditional love.</p>
<p><strong>Key Strengths:</strong> Spiritual warmth, selflessness, healing, and inspiring teachings.</p>
<p><strong>Growth Tip:</strong> Focus on teaching and protecting others without sacrificing your own mental and physical well-being.</p>"""
    },
    "soul_urge": {
        1: """<p><strong>Inner Motivation:</strong> Deep down, you long for total independence, self-direction, and to be first in your endeavors.</p>
<p><strong>Soul Longing:</strong> You crave challenges and look to test your boundaries without being held back by routines or authority.</p>
<p><strong>Inner Peace Tip:</strong> Cultivate internal confidence so you don't feel the need to constantly prove your strength to others.</p>""",
        2: """<p><strong>Inner Motivation:</strong> Your soul yearns for love, emotional security, peace, and intimate companionship.</p>
<p><strong>Soul Longing:</strong> You crave complete harmony in your environment and seek deep connection with a supportive partner.</p>
<p><strong>Inner Peace Tip:</strong> Learn to love yourself first, so you don't seek validation exclusively from partners.</p>""",
        3: """<p><strong>Inner Motivation:</strong> Your heart yearns for creative self-expression, joy, and social connection.</p>
<p><strong>Soul Longing:</strong> You crave creative outlets and need to express your bright ideas, seeking to make the world a happier place.</p>
<p><strong>Inner Peace Tip:</strong> Ground your energies. Avoid spreading yourself too thin over too many social events.</p>""",
        4: """<p><strong>Inner Motivation:</strong> Deep down, you crave absolute security, order, predictability, and stable foundations.</p>
<p><strong>Soul Longing:</strong> You find comfort in routine, hard work, and building a secure home and financial plan.</p>
<p><strong>Inner Peace Tip:</strong> Stay open to spontaneous changes. Rigidity can block flow and abundance.</p>""",
        5: """<p><strong>Inner Motivation:</strong> Your heart's desire is total freedom, adventure, travel, and change.</p>
<p><strong>Soul Longing:</strong> You crave sensory variety and want to escape any form of restriction or repetitive routine.</p>
<p><strong>Inner Peace Tip:</strong> Practice mindfulness to find inner freedom, which doesn't depend on physical location.</p>""",
        6: """<p><strong>Inner Motivation:</strong> Your soul is nourished by taking care of others, family closeness, and beauty.</p>
<p><strong>Soul Longing:</strong> You long to heal, comfort, teach, and be needed by your family and friends.</p>
<p><strong>Inner Peace Tip:</strong> Allow others to make their own mistakes. Nurture without smothering or controlling.</p>""",
        7: """<p><strong>Inner Motivation:</strong> Your heart yearns for quiet contemplation, solitude, and intellectual depth.</p>
<p><strong>Soul Longing:</strong> You seek the answers to life's mysteries and value spiritual truth and scientific logic above all.</p>
<p><strong>Inner Peace Tip:</strong> Avoid cynicism. Trust your intuition and let others close to your heart.</p>""",
        8: """<p><strong>Inner Motivation:</strong> Your deepest urge is to manage resources, achieve status, and build power.</p>
<p><strong>Soul Longing:</strong> You want to lead, manifest financial abundance, and direct material projects successfully.</p>
<p><strong>Inner Peace Tip:</strong> Remember that money is a form of energy. Align your pursuit of wealth with positive human impact.</p>""",
        9: """<p><strong>Inner Motivation:</strong> Your soul longs to heal the world and express universal compassion.</p>
<p><strong>Soul Longing:</strong> You are motivated by global welfare and long for artistic, philosophical, or altruistic expression.</p>
<p><strong>Inner Peace Tip:</strong> Let go of past emotional hurts. Practice forgiveness to clear your heart's energy.</p>""",
        11: """<p><strong>Inner Motivation:</strong> Your heart's urge is spiritual alignment, intuition, and inspiration.</p>
<p><strong>Soul Longing:</strong> You crave deep intuitive understanding and wish to raise the consciousness of those around you.</p>
<p><strong>Inner Peace Tip:</strong> Protect your nervous system. Ground yourself through meditation and nature.</p>""",
        22: """<p><strong>Inner Motivation:</strong> Your soul yearns to build monumental structures or organizations that benefit humanity.</p>
<p><strong>Soul Longing:</strong> You crave massive challenges and want to manifest grand, systematic ideas into physical reality.</p>
<p><strong>Inner Peace Tip:</strong> Stay humble and patient. Focus on execution step-by-step to prevent overwhelm.</p>""",
        33: """<p><strong>Inner Motivation:</strong> Your deepest urge is to offer unconditional guidance, protection, and comfort.</p>
<p><strong>Soul Longing:</strong> You want to protect the vulnerable and guide others with absolute devotion and selflessness.</p>
<p><strong>Inner Peace Tip:</strong> Balance your empathy with self-preservation. You must nurture yourself to nurture the world.</p>"""
    },
    "personality": {
        1: """<p><strong>Outer Projection:</strong> You project an aura of strength, independence, confidence, and authority.</p>
<p><strong>First Impression:</strong> Others see you as highly capable, self-reliant, and sometimes quiet or formal.</p>
<p><strong>Style Preference:</strong> You prefer simple, sharp, tailored, or commanding clothing styles.</p>""",
        2: """<p><strong>Outer Projection:</strong> You appear gentle, warm, cooperative, peaceful, and highly approachable.</p>
<p><strong>First Impression:</strong> People see you as a great listener, cooperative team player, and harmonious presence.</p>
<p><strong>Style Preference:</strong> You favor soft, comfortable, neat, and unpretentious styles.</p>""",
        3: """<p><strong>Outer Projection:</strong> You project a vibrant, charismatic, witty, and fun-loving personality.</p>
<p><strong>First Impression:</strong> Others see you as charming, communicative, and creative. You light up rooms easily.</p>
<p><strong>Style Preference:</strong> You love artistic, colorful, and unique fashion that starts conversations.</p>""",
        4: """<p><strong>Outer Projection:</strong> You appear highly disciplined, organized, serious, and completely reliable.</p>
<p><strong>First Impression:</strong> People view you as honest, practical, conservative, and grounded.</p>
<p><strong>Style Preference:</strong> You prefer neat, classical, functional, and durable clothing.</p>""",
        5: """<p><strong>Outer Projection:</strong> You project a lively, magnetic, exciting, and highly trendsetting exterior.</p>
<p><strong>First Impression:</strong> Others see you as energetic, youthful, witty, and always up for adventure.</p>
<p><strong>Style Preference:</strong> You favor trendy, fashionable, dynamic, and eye-catching clothing styles.</p>""",
        6: """<p><strong>Outer Projection:</strong> You appear warm, nurturing, maternal or paternal, and comforting.</p>
<p><strong>First Impression:</strong> People immediately trust you and seek your advice or care. You project absolute security.</p>
<p><strong>Style Preference:</strong> You choose elegant, cozy, and classic styles that reflect warmth and home.</p>""",
        7: """<p><strong>Outer Projection:</strong> You project a quiet, dignified, observant, and mysterious persona.</p>
<p><strong>First Impression:</strong> Others see you as wise, intellectual, reserved, and hard to read.</p>
<p><strong>Style Preference:</strong> You favor understated, refined, or scholarly clothing styles.</p>""",
        8: """<p><strong>Outer Projection:</strong> You project an aura of executive power, wealth, competence, and success.</p>
<p><strong>First Impression:</strong> People see you as a natural leader, organized, influential, and successful.</p>
<p><strong>Style Preference:</strong> You prefer high-quality, structured, professional, and commanding business attire.</p>""",
        9: """<p><strong>Outer Projection:</strong> You appear broad-minded, highly charismatic, worldly, and compassionate.</p>
<p><strong>First Impression:</strong> Others view you as worldly, creative, generous, and easy to connect with.</p>
<p><strong>Style Preference:</strong> You prefer unique, global, artistic, and relaxed styles.</p>""",
        11: """<p><strong>Outer Projection:</strong> You project a magnetic, spiritual, and somewhat electric energy.</p>
<p><strong>First Impression:</strong> Others see you as visionary, inspiring, and highly sensitive, almost dreamlike.</p>
<p><strong>Style Preference:</strong> You prefer simple, clean, but highly unique styles that project depth.</p>""",
        22: """<p><strong>Outer Projection:</strong> You project the appearance of an extremely capable, solid, and massive organizer.</p>
<p><strong>First Impression:</strong> People see you as someone who can handle massive challenges with complete calm and poise.</p>
<p><strong>Style Preference:</strong> You favor high-quality, structured, and conservative clothing.</p>""",
        33: """<p><strong>Outer Projection:</strong> You project an aura of deep warmth, grace, and saint-like compassion.</p>
<p><strong>First Impression:</strong> Others feel instantly comforted and spiritually uplifted by your presence.</p>
<p><strong>Style Preference:</strong> You prefer warm, graceful, and classic styles that look highly comforting.</p>"""
    }
}

LOSHU_CELLS = {
    1: {
        "name": "Career & Communication",
        "element": "Water",
        "direction": "North",
        "significance": "Represents your career prospects, flow of life, self-expression, and communication skills."
    },
    2: {
        "name": "Relationships & Partnership",
        "element": "Earth",
        "direction": "Southwest",
        "significance": "Governs marriage, romantic relationships, cooperative partnerships, harmony, and sensitivity."
    },
    3: {
        "name": "Knowledge & Family",
        "element": "Wood",
        "direction": "East",
        "significance": "Represents memory, intellect, education, health, and family foundations."
    },
    4: {
        "name": "Wealth & Discipline",
        "element": "Wood",
        "direction": "Southeast",
        "significance": "Governs financial wealth, abundance, systematic discipline, and planning."
    },
    5: {
        "name": "Balance & Stability",
        "element": "Earth",
        "direction": "Center",
        "significance": "The core of the grid, representing focus, willpower, mental stability, and emotional balance."
    },
    6: {
        "name": "Helpful Friends & Luxury",
        "element": "Metal",
        "direction": "Northwest",
        "significance": "Represents guidance from mentors, helpful connections, travel, and material luxury."
    },
    7: {
        "name": "Creativity & Lessons",
        "element": "Metal",
        "direction": "West",
        "significance": "Governs children, creative endeavors, and learning through personal experiences and life setbacks."
    },
    8: {
        "name": "Wisdom & Practicality",
        "element": "Earth",
        "direction": "Northeast",
        "significance": "Represents deep thinking, logical analysis, patience, and money management."
    },
    9: {
        "name": "Fame & Energy",
        "element": "Fire",
        "direction": "South",
        "significance": "Governs name, fame, energy, reputation, ambition, and social recognition."
    }
}

LOSHU_INTERPRETATIONS = {
    1: {
        0: "Missing 1: You may find it difficult to express your innermost feelings to others. Career development might require extra self-discipline and conscious effort to establish clear communication channels.",
        1: "Single 1: You have a moderate ability to communicate, but may find it hard to express your deepest feelings. You enjoy conversing but keep your inner world private.",
        2: "Double 1: The ideal vibration. You are a balanced, expressive, and empathetic communicator. You understand others easily and can voice your thoughts clearly and constructively.",
        3: "Triple 1: You are highly talkative and expressive. While entertaining, you may occasionally struggle to listen or become overly focused on your own ideas during conversations.",
        4: "Four or more 1s: You are highly sensitive and emotional. Expressing yourself verbally can be challenging, and you might feel misunderstood, sometimes resorting to writing or artistic outlets."
    },
    2: {
        0: "Missing 2: You may lack patience and find it difficult to read other people's intentions. Developing intuition and empathy in relationships will require conscious practice.",
        1: "Single 2: You are sensitive, cooperative, and intuitive. You value harmony but can occasionally be easily affected by the moods of those around you.",
        2: "Double 2: Highly balanced sensitivity. You possess excellent intuition, diplomatic skills, and make a supportive, understanding partner.",
        3: "Triple 2: Over-sensitivity. You are highly empathetic but easily hurt. You may experience frequent mood swings or take criticisms too personally.",
        4: "Four or more 2s: Overwhelming sensitivity. You are highly reactive and prone to isolation to protect your emotional energy. Impatience or quick anger can arise."
    },
    3: {
        0: "Missing 3: You may struggle with focus or lack interest in academic or structured learning. Cultivating creative hobbies and mental discipline will help bridge this gap.",
        1: "Single 3: You have a good memory, sharp intellect, and a strong capacity for learning. You are creative and expressive.",
        2: "Double 3: High intellectual and creative power. You possess a vivid imagination and express your ideas exceptionally well through writing or speaking.",
        3: "Triple 3: Your mind is incredibly active but can become scattered. You may start many creative projects but find it difficult to finish them.",
        4: "Four or more 3s: An overactive imagination that can lead to impractical dreams or excessive worry. You need grounding to manifest your high-flying ideas."
    },
    4: {
        0: "Missing 4: You might struggle with routine, organization, and sticking to budgets. Creating structural habits and working systematically is key to your success.",
        1: "Single 4: You are practical, organized, and realistic. You value stability and prefer a systematic approach to tasks.",
        2: "Double 4: Highly organized, detail-oriented, and disciplined. You are the ultimate executor who builds secure foundations through hard work.",
        3: "Triple 4: Highly disciplined but prone to workaholism. You might become rigid, stubborn, or resistant to changes in routine.",
        4: "Four or more 4s: Extreme rigidity and fear of change. You may get bogged down in microscopic details, losing sight of the larger picture."
    },
    5: {
        0: "Missing 5: You may experience instability, struggle with setting clear goals, or find it hard to handle sudden changes. Developing focus and mental balance is highly important.",
        1: "Single 5: You possess good adaptability, mental stability, and determination. You can bounce back from life setbacks effectively.",
        2: "Double 5: Strong willpower and dynamic energy. You are highly determined, adventurous, and capable of leading projects through obstacles.",
        3: "Triple 5: Highly intense willpower that can manifest as stubbornness or aggression. You may take impulsive risks or reject any form of authority.",
        4: "Four or more 5s: Unstable or impulsive energy. You need to cultivate deep mindfulness and grounding to avoid nervous tension or reckless behavior."
    },
    6: {
        0: "Missing 6: You may feel a lack of support from family or friends, or find it hard to attract material comforts. Developing responsibility and warm connections is beneficial.",
        1: "Single 6: You are a protective, home-loving, and helpful person. You value aesthetics and appreciate comfort and luxury.",
        2: "Double 6: Highly creative and family-oriented. You find deep joy in home styling, nurturing others, and surrounding yourself with beauty.",
        3: "Triple 6: Overly protective of family, which can turn into micromanagement or anxiety. Emotional blockages with close relatives can occur.",
        4: "Four or more 6s: Prone to taking on the burdens of others to your own detriment. High expectations can lead to disappointment in friendships."
    },
    7: {
        0: "Missing 7: You might repeat the same mistakes without learning lessons, or lack interest in spiritual matters. Cultivating self-reflection is helpful.",
        1: "Single 7: You learn from your setbacks, possess analytical qualities, and are drawn to understanding the deeper meaning of life.",
        2: "Double 7: Wisdom gained through experiences. You have deep spiritual, philosophical, or analytical insights derived from overcoming challenges.",
        3: "Triple 7: Significant life lessons that lead to high spiritual development. You might experience setbacks in material areas but possess profound inner peace.",
        4: "Four or more 7s: Challenging life lessons. You are highly introspective and may isolate yourself, searching for absolute spiritual truths."
    },
    8: {
        0: "Missing 8: You may struggle with managing finances, planning long-term, or patience. Developing a logical mindset and financial habits is recommended.",
        1: "Single 8: You are logical, patient, and capable of managing finances and resources effectively.",
        2: "Double 8: Highly analytical, deep-thinking, and wise. You have great business acumen and manage material affairs with calm control.",
        3: "Triple 8: Extremely patient and stubborn. You are either highly money-oriented or completely detached from material gains, seeking spiritual wisdom.",
        4: "Four or more 8s: Rigid outlook and potential struggles with patience. You need to stay open-minded and avoid getting stuck in dogmatic patterns."
    },
    9: {
        0: "Missing 9: You may lack motivation, struggle with self-promotion, or feel disconnected from societal issues. Cultivating enthusiasm and a humanitarian outlook is key.",
        1: "Single 9: You have good energy, ambition, and a desire to be appreciated. You care about other people's well-being.",
        2: "Double 9: Passionate, intelligent, and ambitious. You seek success and recognition, utilizing your intellect to build a strong reputation.",
        3: "Triple 9: High, restless energy. You are extremely ambitious and competitive, but need to guard against a short temper or ego clashes.",
        4: "Four or more 9s: Overwhelming drive and restlessness. You have massive expectations and need to manage ego and anger to maintain peace of mind."
    }
}

LOSHU_PLANES = {
    "mental": {
        "name": "Mental Plane (Thought)",
        "cells": [4, 9, 2],
        "type": "Horizontal",
        "description": "Formed by 4-9-2: Represents excellent memory, intellectual strength, deep analytical thinking, and strong planning skills."
    },
    "soul": {
        "name": "Soul Plane (Emotional)",
        "cells": [3, 5, 7],
        "type": "Horizontal",
        "description": "Formed by 3-5-7: Represents high emotional sensitivity, active intuition, empathy, and deep compassion for humanity."
    },
    "practical": {
        "name": "Practical Plane (Physical)",
        "cells": [8, 1, 6],
        "type": "Horizontal",
        "description": "Formed by 8-1-6: Represents realistic application, physical capacity, practical business sense, and strong execution."
    },
    "willpower": {
        "name": "Willpower Plane (Determination)",
        "cells": [4, 3, 8],
        "type": "Vertical",
        "description": "Formed by 4-3-8: Represents stubborn determination, high perseverance, and a relentless drive to stick to your goals."
    },
    "action": {
        "name": "Action Plane",
        "cells": [9, 5, 1],
        "type": "Vertical",
        "description": "Formed by 9-5-1: Represents absolute execution power. You do not wait or hesitate; you take swift actions to implement your ideas."
    },
    "logical": {
        "name": "Logical Plane (Evaluation)",
        "cells": [2, 7, 6],
        "type": "Vertical",
        "description": "Formed by 2-7-6: Represents evaluation, logic, creative analysis, systematic order, and practical judgment."
    },
    "golden": {
        "name": "Golden Plane (Success)",
        "cells": [4, 5, 6],
        "type": "Diagonal",
        "description": "Formed by 4-5-6: The ultimate success line. Indicates massive financial luck, wealth, personal comfort, and name/fame in life."
    },
    "silver": {
        "name": "Silver Plane (Intuition)",
        "cells": [2, 5, 8],
        "type": "Diagonal",
        "description": "Formed by 2-5-8: The line of spiritual intuition. Indicates high mental peace, strong gut feelings, and interest in mystical realms."
    }
}

BIRTHDAY_DESCRIPTIONS = {
    1: "<p><strong>Birthday Talent:</strong> Being born on the 1st, 10th, 19th, or 28th of a month represents high initiative, pioneer drive, and independent leadership. You are built to launch projects, take charge, and stand firmly in your individuality.</p>",
    2: "<p><strong>Birthday Talent:</strong> Being born on the 2nd, 11th, 20th, or 29th of a month (excluding the master number 11's unique path) represents an excellent gift for diplomacy, details, and cooperation. You thrive in partnerships and bring harmony to any environment.</p>",
    3: "<p><strong>Birthday Talent:</strong> Being born on the 3rd, 12th, 21st, or 30th of a month represents high creativity, communication skills, and social charm. You are gifted at self-expression and have an infectious optimism that uplifts others.</p>",
    4: "<p><strong>Birthday Talent:</strong> Being born on the 4th, 13th, 22nd, or 31st of a month (excluding the master number 22's builder vibration) represents a solid gift for organization, order, and practical execution. You are highly disciplined and reliable.</p>",
    5: "<p><strong>Birthday Talent:</strong> Being born on the 5th, 14th, or 23rd of a month represents a love for change, variety, travel, and communication. You adapt incredibly fast to new situations and thrive on adventure.</p>",
    6: "<p><strong>Birthday Talent:</strong> Being born on the 6th, 15th, or 24th of a month represents a deep gift for nurturing, teaching, and artistic design. You are the natural caretaker who handles responsibilities with grace.</p>",
    7: "<p><strong>Birthday Talent:</strong> Being born on the 7th, 16th, or 25th of a month represents a powerful analytical mind, a search for truth, and deep intuition. You excel in research, contemplation, and understanding hidden patterns.</p>",
    8: "<p><strong>Birthday Talent:</strong> Being born on the 8th, 17th, or 26th of a month represents strong executive ability, financial acumen, and leadership drive. You handle material challenges with confidence and realism.</p>",
    9: "<p><strong>Birthday Talent:</strong> Being born on the 9th, 18th, or 27th of a month represents global thinking, high compassion, and humanitarian ideals. You are creative, broad-minded, and serve the collective good.</p>",
    11: "<p><strong>Birthday Talent:</strong> Being born on the 11th or 29th (when it reduces specifically to 11) represents intense intuitive sensitivity and visionary power. You act as an inspirational beacon for those around you.</p>",
    22: "<p><strong>Birthday Talent:</strong> Being born on the 22nd represents the Master Builder talent. You combine massive visionary plans with the practical work ethic required to construct them on a large scale.</p>"
}

KARMIC_LESSON_DESCRIPTIONS = {
    1: "Karmic Lesson 1: Indicates a need to develop self-trust, independence, and initiative. You must learn to stand on your own feet without depending on others.",
    2: "Karmic Lesson 2: Indicates a need to learn tact, cooperation, and sensitivity. You must develop patience and work well in partnerships without trying to dominate.",
    3: "Karmic Lesson 3: Indicates a need to express yourself creatively and overcome self-doubt. You must learn to speak up, write, or perform without fear of criticism.",
    4: "Karmic Lesson 4: Indicates a need to build discipline, system, and stability. You must learn the value of hard work, budgeting, and routine.",
    5: "Karmic Lesson 5: Indicates a need to learn versatility and handle change. You must overcome the fear of adventure and learn to adapt to new situations.",
    6: "Karmic Lesson 6: Indicates a need to accept domestic responsibilities and commitment. You must learn to offer support to your family without building resentment.",
    7: "Karmic Lesson 7: Indicates a need to develop faith, introspection, and study. You must look inwards for answers and avoid superficiality or cynicism.",
    8: "Karmic Lesson 8: Indicates a need to develop material and financial competence. You must learn to direct power, money, and assets responsibly.",
    9: "Karmic Lesson 9: Indicates a need to develop universal compassion and tolerance. You must learn to let go of past hurts and work for the greater good of humanity."
}

KARMIC_DEBT_DESCRIPTIONS = {
    13: "<p><strong>Karmic Debt 13/4 (The Debt of Discipline):</strong> This debt represents past habits of laziness, shortcut-taking, or shifting work onto others. In this life, you will encounter obstacles that require hard work, focus, and systematic discipline. By embracing order and steady effort, you will unlock massive stability and success.</p>",
    14: "<p><strong>Karmic Debt 14/5 (The Debt of Freedom):</strong> This debt represents past misuses of personal freedom, overindulgence, or escaping responsibilities. In this life, you will experience sudden changes and high restlessness. The lesson is to find moderation and commit to your core responsibilities, maintaining focus amidst distractions.</p>",
    16: "<p><strong>Karmic Debt 16/7 (The Debt of Rebirth):</strong> This debt represents past ego-driven behaviors and disregard for others' feelings. It often manifests as sudden 'tower moments' where plans or structures fall apart, forcing a rebuild. The lesson is to release superficial ego, seek spiritual truth, and cultivate genuine humility.</p>",
    19: "<p><strong>Karmic Debt 19/1 (The Debt of Independence):</strong> This debt represents past misuses of power, selfishness, and refusing help. In this life, you may feel isolated or forced to resolve problems completely on your own. The lesson is to stand strong in your individuality while learning to seek and receive help from others with a humble heart.</p>"
}

CHALLENGE_DESCRIPTIONS = {
    0: "<strong>Challenge 0 (The Choice Challenge):</strong> You have a unique path of growth where you face few fixed external obstacles. This demands high conscious choice and self-motivation to find your own path, as you have the talent to master any field.",
    1: "<strong>Challenge 1 (Self-Assertion):</strong> You must overcome feelings of inadequacy, weakness, or dependency. The challenge is to develop true courage, stand on your own feet, and lead without becoming overly aggressive or dictatorial.",
    2: "<strong>Challenge 2 (Sensitivity & Balance):</strong> You are highly sensitive to criticism and tend to avoid conflicts. The challenge is to overcome fear of rejection, speak your mind, and collaborate harmoniously without becoming codependent.",
    3: "<strong>Challenge 3 (Creative Self-Expression):</strong> You may struggle with self-doubt, shyness, or scattering your creative talents. The challenge is to focus your communication, speak or write your truth, and overcome the fear of public judgment.",
    4: "<strong>Challenge 4 (Discipline & Focus):</strong> You may feel disorganized, lack direction, or dislike routine. The challenge is to build systematic habits, work steadily toward long-term goals, and avoid laziness or excessive rigidity.",
    5: "<strong>Challenge 5 (Restlessness & Freedom):</strong> You crave variety but struggle to commit, or conversely, fear change and adventure. The challenge is to find freedom through self-discipline, adapt to transitions, and avoid overindulgence.",
    6: "<strong>Challenge 6 (Responsibility & Idealism):</strong> You may place unrealistic expectations on others, leading to family conflicts or codependency. The challenge is to accept domestic duties, guide without controlling, and practice self-love.",
    7: "<strong>Challenge 7 (Solitude & Faith):</strong> You may struggle with cynicism, skepticism, or fear of looking inward. The challenge is to overcome intellectual pride, connect with your intuition, and share your wisdom rather than isolating yourself.",
    8: "<strong>Challenge 8 (Material Balance):</strong> You may fear financial failure or, conversely, focus too much on power and wealth. The challenge is to master material management, direct authority ethically, and balance physical goals with spiritual principles."
}


