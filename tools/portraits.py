# Portrait crops approved by Sarah on 14 and 16 Nov 2026 (Doc, box 11 crop bullets and Change log). Labels in the site's plain words:
# 'rec' = from the record; 'prob' = probably; 'fam' = the family says. Every person shown has died.
# Held back (no page chosen yet): the Saydah daughters crop from photo B (it opens the same full print as the Antoon and Wassela crops, so it was removed from both pages 17 Nov). Also held back, no person page yet: Joseph A. Awn (Home Reporter 1964), Helen Merhige (1923 passport application). Najeeb Zrake is not on the approved list.
ARTR = ' (our translation, to be confirmed by a native reader)'
LBL = {'rec': 'From the record.', 'page': 'From the page.' , 'prob': 'Probably him: ', 'fam': 'The family says.'}
P = []
def add(f, slugs, cap, label, who=''):
    P.append(dict(file=f, slugs=slugs.split(), cap=cap, label=label))
add('portrait_George-Aoun_1930_Ash-Shams-p104.jpg', 'george', 'George Aoun: printed portrait with its caption, Ash-Shams, 1 October 1930, p.104' + ARTR + '.', 'From the page.')
add('portrait_Khaleel-Saydah_1948_Miraat-al-Gharb-p4.jpg', 'khaleel', 'Khaleel Saydah: the photograph above the line we read as "the late Khalil Sayda", Mira’at al-Gharb, 3 December 1948, p.4' + ARTR + '.', 'From the page.')
add('portrait_Khaleel-W-Saydah_1920_passport-file-description.jpg', 'khaleel', 'Khaleel W. Saydah: photograph in his 1920 passport file.', 'From the record.')
add('portrait_Anthony-Awn_1939_declaration-of-intention.jpg', 'anthony', 'Anthony Aoun (Awn): photograph on his declaration of intention, 4 May 1939, with his signature "Anthony Aoun" beneath.', 'From the record.')
add('portrait_Anthony-Awn_1955_Caravan-p1.jpg', 'anthony', 'Anthony Awn: Caravan, 10 November 1955, p.1, caption "Anthony Awn" under "President of St. Nick’s".', 'The caption names him; probably our Anthony.')
add('portrait_John-Joseph-Awn_1940_declaration-of-intention.jpg', 'john', 'John J. Awn: photograph on his declaration of intention, 1940, with his signature "John J. Awn" beneath.', 'From the record.')
add('portrait_Mitchell-Awn_1939_declaration-of-intention.jpg', 'mitchell', 'Mitchell Awn: photograph on his declaration of intention, 15 November 1939, with his signature "Mitchell Joseph Khoury Aoun" beneath.', 'From the record.')
add('portrait_Mitchell-Awn_1955_Caravan-p1-honored.jpg', 'mitchell', 'Mitchell Awn: Caravan, 24 March 1955, p.1, "To be honored", caption "MITCHELL AWN, above".', 'The caption names him; probably our Mitchell.')
add('portrait_Elias-Awn_1937_declaration-of-intention.jpg', 'elias', 'Elias (Louis) Awn: photograph on his declaration of intention, 1937. The signature is partly covered by a printed note; we read it as "Elias Joseph Khoury Aoun".', 'From the record.')
add('portrait_Helen-Saydah_undated_family-photo-A.jpg', 'helen', 'Helen: family photograph A, undated.', 'The family says (the name is the family’s label on the print).')
add('portrait_Helen-Awn-with-infant-Joseph_undated_family-photo-C.jpg', 'helen', 'Helen with her infant son Joseph: family photograph C, undated.', 'The family says (the names are the family’s labels on the print).')
add('portrait_Anthony-and-Helen-Awn_undated_wedding-family-photo-D.jpg', 'anthony helen', 'Anthony and Helen: their wedding portrait. The print has no date.', 'The family says (the names are the family’s labels on the print).')
add('portrait_Antoon-Saydah_undated_family-photo-B.jpg', '', 'Antoon: from family photograph B (Anton, Wassela and three daughters), undated.', 'The family says (the names are the family’s labels on the print).')
add('portrait_Antoon-W-Saydah_1923_passport-application-image0851.jpg', 'antoon', 'Antoon W. Saydah: photograph on his 1923 passport application.', 'From the record.')
add('portrait_Wassela-Hadad_undated_family-photo-B.jpg', '', 'Wassela: from family photograph B (Anton, Wassela and three daughters), undated.', 'The family says (the names are the family’s labels on the print).')
add('portrait_Wassela-Hadad_undated_family-photo-15-004b.jpg', 'wassela', 'Wassela as a young woman: a studio print emailed by Jackie, Helen’s daughter, on 14 November 2026, undated.', 'The family says, in Jackie’s words; not a record.')
add('portrait_Wassela-Hadad_undated_family-photo-15-007g.jpg', 'wassela', 'Wassela as an older woman: close up from an undated print kept by Jackie, in which she holds Jackie’s first son (left out here).', 'The family says it is her; not a record.')
add('full_family-photo-B.jpg', 'antoon wassela', 'Antoon, Wassela and their three daughters: the whole family photograph, undated. The print carries no names, so we do not say which girl is which.', 'The family says (the names are the family’s labels on the print).')
add('portrait_Evelyn-Saydah_1938_Bay-Ridge-yearbook-p98.jpg', 'evelyn', 'Evelyn Saydah: Bay Ridge High School yearbook "Maroon and White", 1938, p.98, the left photograph of the row that begins with her name.', 'Probably her: the photographs sit between two columns of names and are paired with the names by row.')
for f, cap in (
  ('portrait_Michael-W-Saydah_1915_passport-transcript-7-image658.jpg', 'Michael W. Saydah: photograph with his 1915 passport application (FamilySearch image 658), dated Chicago, 30 November 1915.'),
  ('portrait_Michael-W-Saydah_1919_passport-application-image0317.jpg', 'Michael W. Saydah: photograph on his 1919 passport application (Ancestry copy).'),
  ('portrait_Michael-W-Saydah_1919_passport-transcript-9-image318.jpg', 'Michael W. Saydah: the same 1919 application and photograph, the FamilySearch copy (image 318).'),
  ('portrait_Michael-W-Saydah_1922_passport-application-image0531.jpg', 'Michael W. Saydah: photograph on his 1922 passport application.')):
    add(f, 'michael-saydah', cap, 'From the record. Our identification of the sitter also rests on the family’s word.')
add('portrait_Michael-W-Saydah_undated_passport-transcript-5-image486.jpg', 'michael-saydah', 'Michael W. Saydah: photograph on his 1917 passport application, American Consulate, Venice (FamilySearch image 486), with his signature across the top.', 'From the record; the page names him and the photograph carries his signature.')
add('portrait_Harold-M-Saydah_1921_passport-application-image0443.jpg', 'murad', 'Harold M. Saydah, Murad’s son: photograph on his 1921 passport application.', 'From the record.')
add('portrait_Ferris-M-Saydah_1923_passport-transcript-11-image553.jpg', 'murad', 'Ferris M. Saydah, Murad’s son: photograph on his 1923 passport application (FamilySearch image 553); the signature across the foot reads as his, in our reading.', 'From the record. Our identification also rests on the family’s word.')
add('portrait_Fred-Gorayeb_1921_passport-application-image158.jpg', 'fred-gorayeb', 'Fred Gorayeb: photograph on his 1921 passport application (FamilySearch image 158), with "Fred Naleem Gorayeb" signed beneath.', 'From the record.')

# Family photographs: the person page shows the close crop; the viewer opens the whole print.
FULL = {
 'portrait_Helen-Saydah_undated_family-photo-A.jpg': 'full_family-photo-A.jpg',
 'portrait_Helen-Awn-with-infant-Joseph_undated_family-photo-C.jpg': 'full_family-photo-C.jpg',
 'portrait_Anthony-and-Helen-Awn_undated_wedding-family-photo-D.jpg': 'full_family-photo-D.jpg',
 'portrait_Antoon-Saydah_undated_family-photo-B.jpg': 'full_family-photo-B.jpg',
 'portrait_Wassela-Hadad_undated_family-photo-B.jpg': 'full_family-photo-B.jpg',
 'portrait_Saydah-daughters_undated_family-photo-B.jpg': 'full_family-photo-B.jpg',
 'portrait_Wassela-Hadad_undated_family-photo-15-004b.jpg': 'full_family-photo-15-004b.jpg',
}

# Family photographs from Jackie's collection placed on people pages (23 Nov 2026, Sarah approved). Whole prints; the viewer opens the same print at full size.
add('portrait_Helen-and-Anthony-Awn-dancing_undated_family-photo-15-007r.jpg', 'helen anthony', 'Helen and Anthony dancing at Jackie’s wedding: an undated print kept by Jackie, Helen’s daughter.', 'The family says it shows them; not a record.')
add('portrait_Anthony-and-Helen-Awn-before-children_undated_family-photo-15-008.jpg', 'helen anthony', 'Anthony and Helen, undated: a print kept by Jackie, Helen’s daughter. The family says it shows them before they had children.', 'The family says it shows them; not a record.')
add('portrait_Anthony-Awn-studio_undated_family-photo-15-007n.jpg', 'anthony', 'Anthony: an undated studio portrait from Jackie’s collection.', 'The family says it shows him; not a record.')
add('portrait_Anthony-Awn-pipe-bow-tie_undated_family-photo-15-007b.jpg', 'anthony', 'Anthony with a pipe and a bow tie: an undated print from Jackie’s collection.', 'The family says it shows him; not a record.')
add('portrait_Matilda-Gorayeb-with-baby_undated_family-photo-15-007h.jpg', 'mathilde', 'Matilda holding Jackie’s first son as a baby, with Anthony behind: undated, from Jackie’s collection.', 'The family says it shows them; not a record.')
add('portrait_Syrian-Ladies-Aid-Society-group_undated_family-photo-15-007p.jpg', 'khaleel', 'The Syrian Ladies Aid Society: an undated group portrait, from a copy pinned on a board at Jackie’s. The family says the woman in the middle is Kate, Khaleel’s wife.', 'The family says so; not a record.')
FULL.update({
 'portrait_Helen-and-Anthony-Awn-dancing_undated_family-photo-15-007r.jpg': 'full_15-007r.jpg',
 'portrait_Anthony-and-Helen-Awn-before-children_undated_family-photo-15-008.jpg': 'full_15-008.jpg',
 'portrait_Anthony-Awn-studio_undated_family-photo-15-007n.jpg': 'full_15-007n.jpg',
 'portrait_Anthony-Awn-pipe-bow-tie_undated_family-photo-15-007b.jpg': 'full_15-007b.jpg',
 'portrait_Matilda-Gorayeb-with-baby_undated_family-photo-15-007h.jpg': 'full_15-007h.jpg',
})

# Sisters' prints on Evelyn's and Virginia's pages (23 Nov 2026, Sarah yes).
add('portrait_Saydah-sisters-as-girls_undated_family-photo-15-007l.jpg', 'evelyn virginia', 'Helen, Evelyn and Virginia as girls, left to right: an undated studio print from Jackie’s collection.', 'The family says it shows them; not a record.')
add('portrait_Saydah-sisters-later_undated_family-photo-15-007m.jpg', 'evelyn virginia', 'Virginia, Evelyn and Helen later in life, left to right: an undated color print, framed, from Jackie’s collection.', 'The family says it shows them; not a record.')
add('portrait_Anthony-and-Helen-Awn_undated_family-photo-15-010.jpg', 'helen anthony', 'Anthony and Helen, undated: a print their daughter Marie found. The family says it shows them.', 'The family says it shows them; not a record.')
FULL.update({
 'portrait_Anthony-and-Helen-Awn_undated_family-photo-15-010.jpg': 'full_15-010.jpg',
})
FULL.update({
 'portrait_Saydah-sisters-as-girls_undated_family-photo-15-007l.jpg': 'full_15-007l.jpg',
 'portrait_Saydah-sisters-later_undated_family-photo-15-007m.jpg': 'full_15-007m.jpg',
})
