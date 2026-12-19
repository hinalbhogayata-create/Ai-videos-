# पूजा-महिमा: English text (Gujarati pronunciation is added word-by-word by inject.py from gu.json)
# key -> (English title, [(heading, text), ...])
H1, H2, H3, H4 = 'Why is it performed?', 'Purpose', 'How is it performed?', 'Glory (Mahima)'
M = {
'garbhadhan': ('Garbhadhan Sanskar — the first of the sixteen Sanskars', [
 (H1, 'The Vedic tradition teaches that a child should come into this world through prayer and a pure mind. Garbhadhan is performed so that husband and wife begin family life with devotion, and invite a noble soul into the family.'),
 (H2, 'It purifies the body, mind and intention of the couple. They pray for a healthy, intelligent and virtuous child who will serve the family, society and Dharma.'),
 (H3, 'On an auspicious day chosen by the priest, the couple bathes, wears clean clothes and sits for Ganesh Puja and Sankalp. Vedic mantras are recited for blessings of the gods, and the couple offers prayers with faith and self-control.'),
 (H4, 'The scriptures say that a child born from a sacred intention carries good qualities from the very beginning. Garbhadhan reminds us that parenthood is a sacred duty and a blessing of God.')]),
'pumsavan': ('Pumsavan Sanskar', [
 (H1, 'Pumsavan is performed in the early months of pregnancy, usually in the second or third month. It protects the growing child and the mother during this delicate time.'),
 (H2, 'The prayer is for the healthy growth of the baby, for strength of the mother, and for a child who is brave, wise and full of good qualities.'),
 (H3, 'After Ganesh Puja and Sankalp, the priest recites Vedic mantras. A few drops of the juice of a sacred plant are given to the mother, and the family prays together for the well-being of mother and child.'),
 (H4, 'Pumsavan shows the deep care of our tradition for the unborn child. The whole family joins in blessing the mother, so that she feels loved, protected and peaceful.')]),
'simant': ('Simantonnayan Sanskar (Shrimant)', [
 (H1, 'Simantonnayan is performed in the sixth or eighth month of pregnancy. It is a joyful ceremony to protect the mother and to bless the child, whose mind and senses are now developing.'),
 (H2, 'The mother should remain happy, calm and free from fear. Good thoughts, music and blessings at this time help the child to receive good Sanskars even before birth.'),
 (H3, 'The husband parts the hair of the wife with sacred grass and porcupine quill while mantras are chanted. Musicians sing auspicious songs, elders bless her, and in Gujarati families the lap of the mother is filled with rice, coconut and fruits — Khodo Bharvo.'),
 (H4, 'Shrimant is one of the happiest family ceremonies. It surrounds the mother with love and blessings, and gives the child a joyful welcome before birth.')]),
'jatakarma': ('Jatakarma Sanskar — welcoming the newborn', [
 (H1, 'Jatakarma is performed at the time of birth to welcome the newborn into the family with prayers and blessings.'),
 (H2, 'The father prays for long life, intelligence and strength for the child. It is the first blessing given to the baby in this world.'),
 (H3, 'The father touches the lips of the baby with a little honey and ghee using a gold ring, and whispers sacred words and blessings in the ear of the child. Today it is often done in a simple form after the mother and child are well.'),
 (H4, 'With Jatakarma the child hears the name of God at the very beginning of life. It fills the family with gratitude for the gift of a new life.')]),
'namkaran': ('Namkaran Sanskar — the naming ceremony', [
 (H1, 'A name stays with a person for the whole life. Namkaran is performed, usually on the eleventh or twelfth day after birth, to give the child a meaningful and auspicious name.'),
 (H2, 'The name is chosen according to the birth Nakshatra and Rashi, the family tradition and a good meaning, so that the name itself becomes a daily blessing.'),
 (H3, 'After Ganesh Puja, Sankalp and worship of the family deity, the father speaks the chosen name softly in the right ear of the child. The family repeats the name and blesses the child, and the name is written on a plate of rice.'),
 (H4, 'Every time the child is called by name, the blessing of this ceremony is remembered. A good name gives confidence, identity and a connection with God and the family.')]),
'nishkraman': ('Nishkraman Sanskar — the first outing', [
 (H1, 'Nishkraman is performed in the fourth month, when the child is taken out of the house for the first time.'),
 (H2, 'The child is introduced to the Sun, the Moon and the open world. The prayer is that nature always protects and nourishes the child.'),
 (H3, 'On an auspicious day the parents take the child outside, show the Sun in the morning or the Moon in the evening, and visit a temple for the blessings of God.'),
 (H4, 'This simple Sanskar teaches respect for nature from the very beginning of life, and places the child under the protection of the gods.')]),
'annaprashan': ('Annaprashan Sanskar — the first solid food', [
 (H1, 'Annaprashan is performed in the sixth month, when the child is ready to take food other than milk.'),
 (H2, 'Food is seen as a gift of God. The prayer is for good health, strength and a pure mind, because the scriptures say that pure food makes the mind pure.'),
 (H3, 'After Ganesh Puja and Sankalp, food offered to God — usually sweet rice or kheer — is given to the child with a silver spoon while mantras are chanted. Some families place books, money and other objects before the child as a playful tradition.'),
 (H4, 'Annaprashan reminds the family to always offer food to God first and to eat with gratitude. It is a joyful milestone in the growth of the child.')]),
'mundan': ('Chudakarma Sanskar (Mundan)', [
 (H1, 'Mundan is performed in the first, third or fifth year. The hair from birth is removed so that the child begins a new stage of growth.'),
 (H2, 'It is believed to bring health, long life and purity, and to remove the impurity of the time of birth.'),
 (H3, 'After Ganesh Puja and Sankalp, the hair is wetted with water while mantras are chanted, a few locks are cut first by the father, and then the head is shaved, leaving a Shikha. The hair is offered respectfully in a river or at a temple.'),
 (H4, 'Mundan is a prayer for the healthy and bright future of the child, and in many families it is done at a holy place or temple of the family deity.')]),
'karnavedh': ('Karnavedh Sanskar — piercing of the ears', [
 (H1, 'Karnavedh is performed in the early years of childhood, on an auspicious day, to pierce the ears of the child.'),
 (H2, 'It is done for health and protection, and so that the ears always hear sacred and good words.'),
 (H3, 'After Ganesh Puja and Sankalp, the right ear of a boy is pierced first, and the left ear of a girl first, while mantras are recited. Gold or silver earrings are then worn.'),
 (H4, 'Karnavedh is a prayer that the child will always listen to the words of the Vedas, the elders and the truth.')]),
'vidyarambh': ('Vidyarambh Sanskar — the beginning of learning', [
 (H1, 'Vidyarambh is performed when the child is ready to begin learning letters, usually around the fifth year.'),
 (H2, 'The child begins education with the blessings of Lord Ganesh and Goddess Saraswati, so that learning brings wisdom, humility and success.'),
 (H3, 'After worship of Ganesh, Saraswati and the teacher, the child writes the first letters — often Om and the name of God — on rice or a slate, guided by the father or the teacher.'),
 (H4, 'Our tradition sees knowledge as sacred. Vidyarambh teaches the child to respect books, teachers and learning for the whole life.')]),
'upanayan': ('Upanayan Sanskar (Yagnopavit / Janoi)', [
 (H1, 'Upanayan is the sacred thread ceremony. It marks the second birth of the child into a life of study, discipline and spiritual practice.'),
 (H2, 'The child receives the Yagnopavit and the Gayatri Mantra from the Guru, and takes the vow to live with truth, self-control and respect for knowledge.'),
 (H3, 'After Ganesh Puja, Sankalp and Havan, the child wears the sacred thread, receives the Gayatri Mantra in the ear from the Guru or father, asks for Bhiksha from the mother and elders, and begins daily Sandhya.'),
 (H4, 'Upanayan is one of the most important Sanskars. It connects the child with the Vedic wisdom of the Rishis and opens the door to a disciplined and spiritual life.')]),
'vedarambh': ('Vedarambh Sanskar — beginning the study of the Vedas', [
 (H1, 'Vedarambh is performed after Upanayan, when the student formally begins the study of the Vedas with the Guru.'),
 (H2, 'The student prays for a sharp memory, devotion and the grace of the Guru, so that knowledge is received with respect.'),
 (H3, 'After worship of Ganesh, Saraswati and the Guru, a Havan is performed, and the Guru teaches the first mantras of the Veda which the student repeats with care.'),
 (H4, 'Vedarambh keeps alive the ancient tradition of the Guru and the student, through which the Vedas have been preserved for thousands of years.')]),
'keshant': ('Keshant Sanskar (Godan)', [
 (H1, 'Keshant is performed around the age of sixteen, when the young man shaves his beard for the first time.'),
 (H2, 'It marks the beginning of youth and reminds the student to keep self-control, discipline and purity during this new stage of life.'),
 (H3, 'After Ganesh Puja and Sankalp, the hair and beard are shaved with mantras, a Havan is performed, and a gift — traditionally a cow — is given to the teacher.'),
 (H4, 'Keshant teaches that growing up means taking responsibility, and that strength of youth should be guided by Dharma.')]),
'samavartan': ('Samavartan Sanskar — completion of studies', [
 (H1, 'Samavartan is performed when the student completes education and returns home from the Guru.'),
 (H2, 'The student thanks the Guru, receives final teachings and blessings, and prepares to enter family and social life.'),
 (H3, 'After Ganesh Puja and Havan, the student takes a ceremonial bath, wears new clothes, offers Dakshina to the Guru and listens to the final advice: speak the truth and follow Dharma.'),
 (H4, 'Samavartan is like a graduation blessed by the Vedas. It reminds us that education is complete only when it gives good character.')]),
'antyeshti': ('Antyeshti Sanskar — the last rites', [
 (H1, 'Antyeshti is the last of the sixteen Sanskars. It is performed with respect when a person leaves this world.'),
 (H2, 'The body returns to the five elements, and prayers are offered so that the soul attains peace and moves forward on its journey.'),
 (H3, 'The body is bathed, dressed and carried with the name of God. The son or a close relative performs the rites with mantras, and the family observes the following rituals and Shraddha for peace of the soul.'),
 (H4, 'Antyeshti teaches that the soul is eternal and only the body changes. It gives strength to the family and expresses love and gratitude to the departed.')]),
'shashthi': ('Shashthi Pujan (Chhathi)', [
 (H1, 'Shashthi Pujan is performed on the fifth or sixth night after birth to worship Goddess Shashthi, the protector of children.'),
 (H2, 'The family prays for the protection, health and long life of the newborn and for the well-being of the mother.'),
 (H3, 'A small Puja is arranged near the bed of the mother. The Goddess is worshipped with a lamp, red cloth, kumkum and sweets, and a pen and paper are kept, as it is believed that destiny is written on this night.'),
 (H4, 'Chhathi is a loving family tradition in Gujarat and many parts of India. It places the newborn under the care of the Divine Mother.')]),
'sutika': ('Sutika Snan — purification after childbirth', [
 (H1, 'Sutika Snan is performed after the days of rest following childbirth, usually after ten days, on an auspicious day.'),
 (H2, 'The mother is purified and blessed, and she can again take part in household worship and family life.'),
 (H3, 'The mother takes a ceremonial bath, wears new clothes, worships the family deity and the well, and receives the blessings of elders.'),
 (H4, 'This Sanskar honours the mother and her health, and reminds the family to care for her with love.')]),
'dolarohan': ('Dolarohan — placing the child in the cradle', [
 (H1, 'Dolarohan is performed on the tenth, twelfth, sixteenth or twenty-second day, when the child is placed in the cradle for the first time.'),
 (H2, 'The prayer is for peaceful sleep, good health and the happy growth of the child.'),
 (H3, 'The cradle is decorated and worshipped. After a small Puja, the mother or an elder places the child in the cradle while the women of the family sing lullabies and auspicious songs.'),
 (H4, 'Dolarohan is a sweet family ceremony full of songs and joy, in which everyone blesses the child.')]),
'dugdhapan': ('Dugdhapan — the first feeding ceremony', [
 (H1, 'Dugdhapan is the ceremony connected with the first feeding of the newborn.'),
 (H2, 'The prayer is that the milk of the mother gives the child strength, health and long life.'),
 (H3, 'After a short prayer and blessings from the elders, the mother feeds the child for the first time with mantras for health and nourishment.'),
 (H4, 'This small Sanskar honours the bond between mother and child, the first and purest bond of life.')]),
'vardhapan': ('Vardhapan — the birthday blessing', [
 (H1, 'Vardhapan is performed every year on the birthday according to the Hindu calendar, on the birth Tithi.'),
 (H2, 'The prayer is for long life, good health and protection from obstacles in the coming year.'),
 (H3, 'The child or person bathes, wears new clothes, worships the family deity and the birth Nakshatra, and seeks the blessings of elders. A lamp is lit and charity is given.'),
 (H4, 'Celebrating the birthday with Puja gives it a spiritual meaning. It is a day of gratitude to God for another year of life.')]),
'markandeya': ('Varshvruddhi — Markandeya Pujan', [
 (H1, 'Markandeya Pujan is performed on the birthday, especially of children, to pray for long life.'),
 (H2, 'Rishi Markandeya was blessed by Lord Shiva with eternal life. By worshipping him, we pray for long life, health and protection from untimely death.'),
 (H3, 'After Ganesh Puja and Sankalp, Rishi Markandeya and the eight Chiranjivis are worshipped. Prayers are offered, a thread for long life is tied, and the elders bless the child.'),
 (H4, 'The story of Markandeya shows the power of devotion to Lord Shiva. This Puja gives the family faith, hope and a blessing for a long and healthy life.')]),
'ayyappa': ('Sri Ayyappa Swami Puja', [
 (H1, 'Lord Ayyappa, also called Dharma Shasta, is the son of Hari and Hara. His worship is performed for protection, discipline and spiritual strength, especially during the Mandala season.'),
 (H2, 'Devotees pray for the removal of obstacles, victory over inner weaknesses, good health and peace in the family.'),
 (H3, 'After Ganesh Puja and Mahasankalpa, the Lord is invoked and worshipped with Abhishekam — the special Neyyabhishekam with ghee, Panchamrit, Vibhuti and sandal water — followed by the sixteen Upacharas, Archana, Naivedyam, Aarti and Mantra Pushpam.'),
 (H4, 'The worship of Ayyappa teaches simplicity, equality and self-control. Every devotee is called Swami, which reminds us that God lives in every heart.')]),
'murugan': ('Sri Subrahmanya (Murugan) Puja', [
 (H1, 'Lord Subrahmanya, also known as Murugan, Skanda and Kartikeya, is the son of Lord Shiva and Goddess Parvati and the commander of the divine army.'),
 (H2, 'Devotees pray for courage, wisdom, victory over enemies and obstacles, good health and the blessing of children.'),
 (H3, 'After Ganesh Puja and Mahasankalpa, the Lord is worshipped with Abhishekam of milk, Panchamrit, rose water and Vibhuti, followed by the sixteen Upacharas, Archana with his holy names, Naivedyam, Aarti and Mantra Pushpam.'),
 (H4, 'Murugan is especially loved in South India. His Vel, the divine spear, destroys ignorance, and his worship gives strength and clarity of mind.')]),
'venkatesha': ('Sri Venkateswara (Balaji) Puja', [
 (H1, 'Lord Venkateswara of Tirumala, also called Balaji and Srinivasa, is a form of Lord Vishnu who blesses devotees in Kali Yuga.'),
 (H2, 'Devotees pray for prosperity, peace in the family, removal of difficulties and the grace of Goddess Lakshmi, who lives in the heart of the Lord.'),
 (H3, 'After Ganesh Puja and Mahasankalpa, Thirumanjanam is performed with Purusha Suktam and Shri Suktam. Then the Lord is worshipped with the sixteen Upacharas, Archana with Tulsi leaves, Naivedyam, Aarti and Mantra Pushpam.'),
 (H4, 'It is believed that whoever remembers Lord Venkateswara with faith is never without protection. Friday Thirumanjanam is especially sacred.')]),
'lalita': ('Sri Lalita Mahatripurasundari Puja (Sri Chakra)', [
 (H1, 'Goddess Lalita Mahatripurasundari is the supreme Divine Mother, worshipped in the form of the Sri Chakra.'),
 (H2, 'Devotees pray for peace, prosperity, happiness in married life, wisdom and spiritual progress.'),
 (H3, 'After Ganesh Puja and Mahasankalpa, the Sri Chakra is worshipped with Abhishekam while reciting the Lalita Sahasranama, followed by the sixteen Upacharas, Kumkum Archana, Navavarana worship, Naivedyam, Aarti and Mantra Pushpam.'),
 (H4, 'The Lalita Sahasranama says that the Divine Mother fulfils all good wishes of her devotees. Her worship brings beauty, harmony and grace into life.')]),
'tulsi-vivah': ('Tulsi Vivah Pujan', [
 (H1, 'Tulsi Vivah is performed on Kartik Shukla Ekadashi or Dwadashi, when Goddess Tulsi is married to Lord Vishnu in the form of Shaligram or Lord Krishna.'),
 (H2, 'It marks the end of Chaturmas and the beginning of the wedding season. Families pray for a happy married life, prosperity and the blessings of Lord Vishnu.'),
 (H3, 'The Tulsi plant is decorated like a bride. After Ganesh Puja and Sankalp, all the rituals of a Hindu wedding are performed — Kanyadaan, Mangal Pheras and Aarti — with joy and devotion.'),
 (H4, 'The scriptures say that performing Tulsi Vivah gives the merit of Kanyadaan. Tulsi is very dear to Lord Vishnu, and her worship purifies the home.')]),
'tarpan': ('Nitya Tarpan Vidhi', [
 (H1, 'Tarpan means offering water with devotion to the gods, the Rishis and the ancestors. It is part of the daily duty of a householder.'),
 (H2, 'Through Tarpan we express gratitude to those who gave us life, knowledge and protection, and we receive their blessings.'),
 (H3, 'Facing the proper direction and holding the sacred thread in the proper way, water mixed with sesame or rice is offered from the hands with mantras — first to the gods, then to the Rishis, and then to the ancestors.'),
 (H4, 'The scriptures say that ancestors pleased by Tarpan bless the family with peace, health and progress. It is a simple daily act of love and gratitude.')]),
'shrichakra': ('Shri Vidya Nityakarma — daily worship of the Sri Chakra', [
 (H1, 'Shri Vidya is the sacred tradition of worshipping the Divine Mother Lalita Tripurasundari through the Sri Chakra and her mantras.'),
 (H2, 'Daily worship brings peace of mind, inner strength, prosperity and the grace of the Divine Mother, and leads the devotee on the path of spiritual knowledge.'),
 (H3, 'After Sandhya, purification and Nyasa, the Sri Chakra is worshipped step by step with the Guru Paduka, the Avarana deities, Archana and Naivedyam, according to the instructions of the Guru.'),
 (H4, 'The Sri Chakra is considered the form of the Divine Mother herself. Worship done with devotion and the guidance of a Guru brings complete fulfilment.')]),
}
